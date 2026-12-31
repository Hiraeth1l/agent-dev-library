#!/usr/bin/env python3
"""Agent Dev Library tool. Standard library only; needs git on PATH.

  python tools/library.py check   [--filter REGEX]  which local copies are behind upstream (no download)
  python tools/library.py update  [--filter REGEX]  pull the latest version of local copies
  python tools/library.py restore [--filter REGEX]  download repos you don't have yet (shallow, no LFS)
  python tools/library.py refresh                   re-read GitHub data (stars, archived, renames, last push, latest release)
  python tools/library.py stats   [--filter REGEX]  recount files/size/skills of local copies
  python tools/library.py index                     rebuild VAULT_INDEX.md from data/repos.json
  python tools/library.py dedupe  [--dry-run]       (all repos) keep one copy of each identical file; hide the rest (data/duplicates.json says where)

GitHub calls use GITHUB_TOKEN (or `gh auth token`) when available; without one GitHub allows 60 calls an hour.
"""
import argparse, concurrent.futures as cf, json, os, re, shutil, subprocess, sys, tarfile, time, urllib.error, urllib.request
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "repos.json")
GIT_ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_LFS_SKIP_SMUDGE": "1"}
BAD_NAME = re.compile(r'[:|<>*?"]')  # characters Windows can't store in file names


def load():
    return json.load(open(DATA, encoding="utf-8"))


def save(rows):
    json.dump(rows, open(DATA, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(DATA, "a", encoding="utf-8").write("\n")


def pick(rows, rx):
    return [r for r in rows if not rx or re.search(rx, r["path"] + " " + r["repo"], re.I)]


def git(*args, cwd=None):
    return subprocess.run(["git", "-c", "core.longpaths=true", *args], cwd=cwd, env=GIT_ENV,
                          capture_output=True, text=True, encoding="utf-8", errors="replace")


def local(r):
    return os.path.join(ROOT, *r["path"].split("/"))


def present(r):
    return os.path.isdir(os.path.join(local(r), ".git"))


def unpack_without_bad_names(d):
    """Windows can't check out some file names; extract everything else from the downloaded commit."""
    tar = os.path.join(d, ".git", "library-unpack.tar")
    if git("-c", "core.protectNTFS=false", "archive", "-o", tar, "HEAD", cwd=d).returncode:  # writes a tar, not files
        return None
    with tarfile.open(tar) as t:
        members = t.getmembers()
        renamed = [m for m in members if BAD_NAME.search(m.name)]
        for m in renamed:
            m.name = safe_name(m.name)
        t.extractall(d, members=members, filter="data")  # "data" filter blocks absolute paths and ../ escapes
    os.remove(tar)
    return len(renamed)


def safe_name(name):
    return BAD_NAME.sub("_", name.replace(":", " -"))


def cmd_restore(rows, rx):
    def one(r):
        d = local(r)
        if present(r):
            return f"SKIP  {r['repo']}"
        p = git("clone", "--depth", "1", "--single-branch", "--no-tags", f"https://github.com/{r['repo']}.git", d)
        if p.returncode == 0:
            return f"OK    {r['repo']}"
        if "invalid path" in p.stderr and os.path.isdir(os.path.join(d, ".git")):
            skipped = unpack_without_bad_names(d)
            if skipped is not None:
                return f"OK    {r['repo']} ({skipped} file names this OS can't store were renamed)"
        shutil.rmtree(d, ignore_errors=True)  # so the next run retries it
        return f"FAIL  {r['repo']} :: {p.stderr.strip().splitlines()[-1] if p.stderr.strip() else p.returncode}"
    run_all(one, pick(rows, rx))


def remote_head(r):
    p = git("ls-remote", f"https://github.com/{r['repo']}.git", "HEAD")
    return p.stdout.split()[0] if p.returncode == 0 and p.stdout else None


def cmd_check(rows, rx):
    def one(r):
        if not present(r):
            return None
        mine, theirs = git("rev-parse", "HEAD", cwd=local(r)).stdout.strip(), remote_head(r)
        if not theirs:
            return f"GONE  {r['repo']} (not reachable upstream: deleted, renamed or private)"
        return f"OLD   {r['repo']}" if mine != theirs else None
    out = run_all(one, pick(rows, rx), quiet=True)
    print("\n".join(out) if out else "All local copies match upstream.")


def cmd_update(rows, rx):
    def one(r):
        if not present(r):
            return None
        d = local(r)
        before = git("rev-parse", "HEAD", cwd=d).stdout.strip()
        if git("fetch", "--depth", "1", "origin", "HEAD", cwd=d).returncode:
            return f"FAIL  {r['repo']} (fetch failed)"
        after = git("rev-parse", "FETCH_HEAD", cwd=d).stdout.strip()
        if before == after:
            return None
        if git("reset", "--hard", "FETCH_HEAD", cwd=d).returncode and unpack_without_bad_names(d) is None:
            return f"FAIL  {r['repo']} (could not apply the new version)"
        return f"NEW   {r['repo']} (updated: rescan before trusting it, see SECURITY.md)"
    out = run_all(one, pick(rows, rx), quiet=True)
    print("\n".join(out) if out else "Everything was already up to date.")


KEEP_ALWAYS = re.compile(r"(^|/)(licen[cs]e|copying|notice|readme)(\.[^/]*)?$", re.I)
DUPS = os.path.join(ROOT, "data", "duplicates.json")


def tracked_files(d):
    """(blob id, path) for every non-empty file in HEAD, read from git, so hidden files still count."""
    p = git("ls-tree", "-r", "-l", "-z", "HEAD", cwd=d)
    for e in p.stdout.split("\0"):
        meta, _, path = e.partition("\t")
        parts = meta.split()
        if len(parts) == 4 and parts[1] == "blob" and parts[0] != "120000" and parts[3] not in ("-", "0"):
            yield parts[2], path


def sparse_escape(path):
    s = re.sub(r"([\\*?\[!#])", r"\\\1", path)  # gitignore-style pattern, matched literally
    return "/" + (s[:-1] + "\\ " if s.endswith(" ") else s)


def cmd_dedupe(rows, dry):
    """Keep one copy of every identical file across all local repos; hide the rest with sparse-checkout."""
    have = [r for r in rows if present(r)]
    with cf.ThreadPoolExecutor(16) as ex:
        files = dict(zip((r["repo"] for r in have), ex.map(lambda r: list(tracked_files(local(r))), have)))
    # "exclude" in repos.json: top folders we do not keep on disk (generated files, translations)
    exclude = {r["repo"]: tuple(r.get("exclude", ())) for r in have}
    files = {repo: [(b, p) for b, p in fs if not (exclude[repo] and p.startswith(exclude[repo]))] for repo, fs in files.items()}
    # repos unpacked from a tar (names Windows can't store) can't use sparse-checkout, and update would undo it
    skip = {repo for repo, fs in files.items() if any(BAD_NAME.search(p) or "\n" in p for _, p in fs)}
    stars = {r["repo"]: (r.get("meta") or {}).get("stars") or 0 for r in have}
    folder = {r["repo"]: r["path"] for r in have}
    docs = [os.path.join(ROOT, "AGENTS.md")] + [os.path.join(ROOT, "00 Glossary", f) for f in os.listdir(os.path.join(ROOT, "00 Glossary"))]
    refs = {m.rstrip("/") for f in docs if f.endswith(".md") for m in re.findall(r"`(\d\d [^`]+?)`", open(f, encoding="utf-8").read())}
    linked = lambda path: any(path == x or path.startswith(x + "/") for x in refs)
    copies = {}
    for repo, fs in files.items():
        for blob, path in fs:
            if repo not in skip and not KEEP_ALWAYS.search(path):
                copies.setdefault(blob, []).append((repo, path))
    hide, where = {}, {}
    for blob, c in copies.items():
        if len(c) < 2:
            continue
        # a copy the glossary or AGENTS.md links to wins, then the most-starred repo, then the shortest path
        c.sort(key=lambda x: (not linked(f"{folder[x[0]]}/{x[1]}"), -stars[x[0]], len(x[1]), x[0], x[1]))
        for repo, path in c[1:]:
            hide.setdefault(repo, []).append(path)
            where[f"{repo}/{path}"] = f"{c[0][0]}/{c[0][1]}"
    total = sum(len(f) for f in files.values())
    print(f"{total} files in {len(have)} repos; {len(where)} are copies of a file kept elsewhere, in {len(hide)} repos"
          f" ({len(skip)} repos with names Windows can't store were left as they are)")
    for repo, fs in files.items():
        if fs and len(hide.get(repo, [])) == len(fs):
            print(f"ALL-COPY {repo} (every file exists in another repo: consider removing it)")
    if dry:
        return
    def one(r):
        d, paths = local(r), sorted(hide.get(r["repo"], []))
        sparse = ["git", "-c", "core.longpaths=true", "-c", "core.ignorecase=false", "sparse-checkout"]
        if not paths and not exclude[r["repo"]]:
            if git("config", "--get", "core.sparseCheckout", cwd=d).stdout.strip() != "true":
                return None
            p = subprocess.run(sparse + ["disable"], cwd=d, env=GIT_ENV, capture_output=True)
        else:
            patterns = "/*\n" + "".join("!" + sparse_escape(x) + "\n" for x in (*exclude[r["repo"]], *paths))
            p = subprocess.run(sparse + ["set", "--no-cone", "--stdin"], cwd=d, env=GIT_ENV,
                               input=patterns.encode("utf-8"), capture_output=True)
        if p.returncode:
            for x in paths:
                where.pop(f"{r['repo']}/{x}", None)
            return f"FAIL  {r['repo']} :: {p.stderr.decode('utf-8', 'replace').strip()[-200:]}"
        return f"HID   {r['repo']} ({len(paths)} copies)"
    out = run_all(one, have, quiet=True)
    print("\n".join(o for o in out if o.startswith("FAIL")) or f"{len(out)} repos changed, no failures.")
    with open(DUPS, "w", encoding="utf-8") as f:
        json.dump(dict(sorted(where.items())), f, indent=0, ensure_ascii=False)


def token():
    if os.environ.get("GITHUB_TOKEN"):
        return os.environ["GITHUB_TOKEN"]
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True).stdout.strip() or None
    except OSError:
        return None


def api(path, tok):
    req = urllib.request.Request(f"https://api.github.com/{path}", headers={
        "Accept": "application/vnd.github+json", "User-Agent": "agent-dev-library",
        **({"Authorization": f"Bearer {tok}"} if tok else {})})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code not in (500, 502, 503, 504) or attempt == 3:
                raise
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            if attempt == 3:
                raise
        time.sleep(2 ** attempt)


def cmd_refresh(rows):
    tok = token()
    def one(r):
        try:
            return refresh_one(r)
        except Exception as e:  # one bad repo shouldn't stop the rest; its old data is kept
            return f"FAIL  {r['repo']} :: {e}"
    def refresh_one(r):
        m = api(f"repos/{r['repo']}", tok)
        if m is None:
            r["meta"] = {**r.get("meta", {}), "status": "missing upstream"}
            return f"GONE  {r['repo']}"
        rel = api(f"repos/{m['full_name']}/releases/latest", tok)
        # A rename or transfer can mean a new owner: keep the old name and flag it until someone reviews it
        # (accept it by editing "repo" in data/repos.json).
        moved = m["full_name"].lower() != r["repo"].lower()
        r["meta"] = {"desc": m.get("description") or "", "stars": m["stargazers_count"],
                     "license": (m.get("license") or {}).get("spdx_id") or "", "lang": m.get("language") or "",
                     "topics": m.get("topics", [])[:6], "archived": m["archived"], "pushed": m["pushed_at"][:10],
                     "release": (rel or {}).get("tag_name", ""), "release_date": ((rel or {}).get("published_at") or "")[:10],
                     "status": f"moved to {m['full_name']}, review before trusting" if moved
                     else "archived" if m["archived"] else "active"}
        return f"MOVED {r['repo']} -> {m['full_name']} (kept the old name until reviewed)" if moved else None
    run_all(one, rows, quiet=False, workers=6)
    save(rows)


def cmd_stats(rows, rx=None):
    def one(r):
        if not present(r):
            return None
        files = size = skills = 0
        for d, dirs, names in os.walk(local(r)):
            dirs[:] = [x for x in dirs if x != ".git"]
            files += len(names)
            skills += "SKILL.md" in names and "node_modules" not in d
            size += sum(os.path.getsize(os.path.join(d, n)) for n in names if os.path.isfile(os.path.join(d, n)))
        r["local"] = {"files": files, "mb": round(size / 1e6), "skills": skills}
    run_all(one, pick(rows, rx), quiet=True)
    save(rows)


def cell(s):
    return re.sub(r"\s+", " ", str(s or "").replace("|", "/").replace("\N{EM DASH}", "-")).strip() or "-"


def cmd_index(rows):
    rows.sort(key=lambda r: (r["path"].split("/")[0], r["path"].count("/") > 1, r["path"].lower()))
    skills = sum(r.get("local", {}).get("skills", 0) for r in rows)
    out = ["# VAULT_INDEX", "",
           f"One line per repo ({len(rows)} repos, {skills:,} AI skills). GitHub data refreshed {date.today()}. Format:",
           "`name | path | github | stars | licence | language | last push | latest release | files | skills | topics | what it is | warning`.",
           "Grep this file with 2-4 related words, then open only the repos you need. `last push` and `latest release` "
           "show how fresh upstream is; run `python tools/library.py check` to see if your local copy is behind.", ""]
    section = sub = None
    for r in rows:
        parts = r["path"].split("/")
        if parts[0] != section:
            section, sub = parts[0], None
            out += ([""] if out[-1] else []) + [f"## {section} ({sum(1 for x in rows if x['path'].split('/')[0] == section)})", ""]
        s = "/".join(parts[1:-1]) or None
        if s != sub:
            sub = s
            if sub:
                out += ["", f"### {sub}", ""]
        m, l = r.get("meta", {}), r.get("local", {})
        warn = [r["warning"]] if r.get("warning") else []
        if m.get("status") in ("archived", "missing upstream"):
            warn.append(f"{m['status']}: no longer maintained, check for a successor")
        elif str(m.get("status", "")).startswith("moved to"):
            warn.append(m["status"])
        rel = f"{m['release']} ({m['release_date']})" if m.get("release") else "-"
        out.append(" | ".join([f"- {parts[-1]}", r["path"], r["repo"], f"{m.get('stars', 0):,} stars", cell(m.get("license")),
                               cell(m.get("lang")), cell(m.get("pushed")), rel,
                               f"{l.get('files', 0):,} files {l.get('mb', 0):,} MB" if l else "-",
                               f"{l['skills']} skills" if l.get("skills") else "-", cell(", ".join(m.get("topics", []))),
                               cell(m.get("desc")), ("WARNING: " + "; ".join(warn)) if warn else ""]).rstrip(" |"))
    open(os.path.join(ROOT, "VAULT_INDEX.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    sec = os.path.join(ROOT, "SECURITY.md")  # keep its warning count in step with the index
    if os.path.exists(sec):
        text = open(sec, encoding="utf-8", newline="").read()
        nwarn = sum("WARNING:" in line for line in out)
        open(sec, "w", encoding="utf-8", newline="").write(
            re.sub(r"\d+ repos carry a `WARNING:` line", f"{nwarn} repos carry a `WARNING:` line", text))
    print(f"VAULT_INDEX.md: {len(rows)} repos")


def run_all(fn, rows, quiet=False, workers=6):
    results = []
    with cf.ThreadPoolExecutor(workers) as ex:
        for line in ex.map(fn, rows):
            if line:
                results.append(line)
                if not quiet:
                    print(line, flush=True)
    return results


def selftest():
    assert sparse_escape("a/[x] #1!.md") == "/a/\\[x] \\#1\\!.md" and sparse_escape("b ") == "/b\\ "
    assert KEEP_ALWAYS.search("x/LICENSE.txt") and KEEP_ALWAYS.search("README.md") and not KEEP_ALWAYS.search("docs/license-check.py")
    assert BAD_NAME.search("svelte:a11y.md") and BAD_NAME.search("sources/||") and not BAD_NAME.search("ok/name.md")
    assert cell("a | b\n c") == "a / b c" and cell("") == "-"
    assert safe_name("Section 01: Intro.md") == "Section 01 - Intro.md" and safe_name("sources/||") == "sources/__"
    assert pick([{"path": "07 Games/Godot/x", "repo": "a/b"}], "godot") and not pick([{"path": "x", "repo": "a/b"}], "godot")


def main():
    selftest()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["check", "update", "restore", "refresh", "stats", "index", "dedupe"])
    ap.add_argument("--dry-run", action="store_true", help="dedupe: only count, change nothing")
    ap.add_argument("--filter", help="regex on folder path or owner/repo")
    a = ap.parse_args()
    rows = load()
    if a.filter and not pick(rows, a.filter):
        print(f"No repos match --filter {a.filter!r}. Search VAULT_INDEX.md for the exact owner/repo.")
        return 1
    {"check": lambda: cmd_check(rows, a.filter), "update": lambda: cmd_update(rows, a.filter),
     "restore": lambda: cmd_restore(rows, a.filter), "refresh": lambda: cmd_refresh(rows),
     "stats": lambda: cmd_stats(rows, a.filter), "index": lambda: cmd_index(rows), "dedupe": lambda: cmd_dedupe(rows, a.dry_run)}[a.command]()


if __name__ == "__main__":
    sys.exit(main())
