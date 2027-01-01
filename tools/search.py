#!/usr/bin/env python3
"""Word index over both E: libraries. Standard library only.

  python tools/search.py build          add new and changed files, drop deleted ones
  python tools/search.py WORDS [-n 10]  best matching files, with the first matching line
  python tools/search.py test           self-check on a temp folder
"""
import argparse, os, re, sqlite3, sys, tempfile, time

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOTS = [HERE, r"E:\Roblox Dev Libraries"]
DB = os.path.join(HERE, "data", "search.db")
TEXT = {".md", ".mdx", ".txt", ".rst"}  # code is searched with ripgrep; only its file name is indexed
SKIP = {".git", "node_modules", "dist", "__pycache__", "_Original Zips", "i18n", "translations", "locales"}
TRANSLATED = re.compile(r"^(zh|ja|ko|pt|es|fr|de|ru|tr|vi|ar|it|id|th|pl|nl|hi|uk)([-_][A-Za-z]{2,4})?$")
MAX_BYTES = 500_000


def connect(db):
    c = sqlite3.connect(db)
    c.execute("create table if not exists files(id integer primary key, path text unique, stamp text)")
    c.execute("create virtual table if not exists words using fts5(name, body, content='', contentless_delete=1, tokenize='porter unicode61')")
    return c


def walk(root):
    for d, dirs, files in os.walk("\\\\?\\" + root if os.name == "nt" else root):
        dirs[:] = [x for x in dirs if x not in SKIP and not TRANSLATED.match(x)]
        for f in files:
            full = os.path.join(d, f)
            yield full, full.removeprefix("\\\\?\\")


def build(c, roots):
    known = {p: (i, s) for i, p, s in c.execute("select id, path, stamp from files")}
    seen, changed = set(), 0
    for root in roots:
        for full, path in walk(root):
            try:
                st = os.stat(full)
            except OSError:
                continue
            seen.add(path)
            stamp = f"{st.st_mtime_ns}:{st.st_size}"
            old = known.get(path)
            if old and old[1] == stamp:
                continue
            body = ""
            if os.path.splitext(path)[1].lower() in TEXT and st.st_size <= MAX_BYTES:
                try:
                    with open(full, encoding="utf-8", errors="ignore") as fh:
                        body = fh.read()
                except OSError:
                    continue
            if old:
                c.execute("delete from words where rowid=?", (old[0],))
                c.execute("update files set stamp=? where id=?", (stamp, old[0]))
                rowid = old[0]
            else:
                rowid = c.execute("insert into files(path, stamp) values(?,?)", (path, stamp)).lastrowid
            c.execute("insert into words(rowid, name, body) values(?,?,?)", (rowid, os.path.relpath(path, root), body))
            changed += 1
            if changed % 20000 == 0:
                c.commit()
    gone = [known[p][0] for p in known.keys() - seen]
    c.executemany("delete from words where rowid=?", [(i,) for i in gone])
    c.executemany("delete from files where id=?", [(i,) for i in gone])
    c.commit()
    return len(seen), changed, len(gone)


def search(c, query, n):
    words = re.findall(r"\w+", query)
    if not words:
        return []
    out = []
    sql = ("select path from words join files on files.id = words.rowid "
           "where words match ? order by (path like '%.md' or path like '%.mdx') desc, bm25(words, 4.0, 1.0) limit ?")
    for joiner in (" ", " OR "):  # all words first; any word only when nothing has them all
        match = joiner.join(f'"{w}"' for w in words)
        out = [p for (p,) in c.execute(sql, (match, n))]
        if out:
            break
    return [(p, first_line(p, words)) for p in out]


def first_line(path, words):
    if os.path.splitext(path)[1].lower() not in TEXT:
        return ""
    rx = re.compile("|".join(map(re.escape, words)), re.I)
    try:
        with open("\\\\?\\" + path if os.name == "nt" else path, encoding="utf-8", errors="ignore") as fh:
            return next((f"{i}: {line.strip()[:160]}" for i, line in enumerate(fh, 1) if rx.search(line)), "")
    except OSError:
        return ""


def selftest():
    with tempfile.TemporaryDirectory() as d:
        root = os.path.join(d, "lib")
        os.makedirs(os.path.join(root, "zh-CN"))
        a = os.path.join(root, "a.md")
        open(a, "w").write("intro\npostgres migration rules\n")
        open(os.path.join(root, "zh-CN", "b.md"), "w").write("postgres migration")
        c = connect(os.path.join(d, "t.db"))
        assert build(c, [root]) == (1, 1, 0)
        assert search(c, "postgres migrations", 5) == [(a, "2: postgres migration rules")]
        open(a, "w").write("something else entirely\n")
        assert build(c, [root])[1] == 1 and search(c, "postgres", 5) == []
        os.remove(a)
        assert build(c, [root])[2] == 1
        c.close()
    print("ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("words", nargs="+")
    ap.add_argument("-n", type=int, default=10)
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if args.words == ["test"]:
        return selftest()
    if args.words == ["build"]:
        t = time.time()
        total, changed, gone = build(connect(DB), [r for r in ROOTS if os.path.isdir(r)])
        return print(f"{total} files, {changed} indexed, {gone} removed, {time.time() - t:.0f}s, {os.path.getsize(DB) // 2**20} MB")
    if not os.path.exists(DB):
        sys.exit("No index yet: run  python tools/search.py build")
    for path, line in search(connect(DB), " ".join(args.words), args.n):
        print(path + (f"\n    {line}" if line else ""))


if __name__ == "__main__":
    main()
