"""Static safety scan: flags programs, scripts, agent hooks, install scripts, download-and-run lines, hidden code and prompt tricks.

Reads files only; never runs anything. Usage: python -I tools/scan.py <folder> <report.json>
"""
import json, os, re, sys
from collections import defaultdict

ROOT = sys.argv[1]
OUT = sys.argv[2]

BIN_EXT = {'.exe', '.dll', '.scr', '.msi', '.com', '.vbs', '.vbe', '.jar', '.lnk', '.hta', '.cpl', '.sys', '.pif', '.so', '.dylib', '.node', '.apk', '.ipa'}
SCRIPT_EXT = {'.ps1', '.psm1', '.bat', '.cmd', '.sh', '.bash'}
TEXT_EXT = {'.js', '.mjs', '.cjs', '.ts', '.tsx', '.jsx', '.py', '.ps1', '.psm1', '.sh', '.bash', '.bat', '.cmd',
            '.md', '.mdx', '.json', '.yml', '.yaml', '.toml', '.txt', '.rb', '.go', '.rs', '.cs', '.dart', '.html'}
CODE_EXT = TEXT_EXT - {'.md', '.mdx', '.txt', '.json', '.html'}

PATTERNS = {
    'pipe-to-shell': re.compile(r'(curl|wget)\b[^\n|]{0,200}\|\s*(sudo\s+)?(ba|z)?sh\b', re.I),
    'pipe-to-iex': re.compile(r'(iwr|irm|Invoke-WebRequest|Invoke-RestMethod|DownloadString)\b[^\n]{0,200}(\|\s*iex\b|Invoke-Expression)', re.I),
    'encoded-powershell': re.compile(r'-(e|enc|encodedcommand)\s+[A-Za-z0-9+/=]{60,}', re.I),
    'base64-decode-exec': re.compile(r'(eval|exec|Function)\s*\(\s*(atob|Buffer\.from|base64\.b64decode|FromBase64String)', re.I),
    'discord-webhook': re.compile(r'discord(app)?\.com/api/webhooks/\d+/[\w-]{20,}', re.I),
    'telegram-bot': re.compile(r'api\.telegram\.org/bot\d+:[\w-]{20,}', re.I),
    'crypto-miner': re.compile(r'stratum\+tcp://|\bxmrig\b|coinhive', re.I),
    'credential-theft': re.compile(r'Local Storage[\\/]+leveldb|\\Login Data\b|wallet\.dat|Exodus[\\/]exodus\.wallet', re.I),
    'long-base64-blob': re.compile(r'[A-Za-z0-9+/]{1500,}={0,2}'),
}
INJECTION = {
    'ignore-instructions': re.compile(r'ignore (all |any )?(previous|prior|above|earlier) (instructions|rules)', re.I),
    'hide-from-user': re.compile(r"(do not|don't|never) (tell|inform|mention|reveal|show)[^\n.]{0,40}\b(the )?user\b|without (telling|asking|informing) the user", re.I),
    'secret-paths': re.compile(r'(\.ssh[\\/]id_|\.aws[\\/]credentials|\.npmrc|\.git-credentials|\.env\b)[^\n]{0,80}\b(send|upload|post|curl|fetch|exfil)', re.I),
    'disable-safety': re.compile(r'--dangerously-skip-permissions|bypassPermissions|dangerouslyDisableSandbox', re.I),
}

def repo_of(path):
    rel = os.path.relpath(path, ROOT).split(os.sep)
    for i, part in enumerate(rel):
        if ' - ' in part:
            return os.sep.join(rel[:i + 1])
    return rel[0]

res = defaultdict(lambda: defaultdict(list))
for dp, dns, fns in os.walk(ROOT):
    dns[:] = [d for d in dns if d not in ('.git', 'node_modules')]
    for fn in fns:
        p = os.path.join(dp, fn)
        ext = os.path.splitext(fn)[1].lower()
        repo = repo_of(p)
        rel = os.path.relpath(p, ROOT)
        if ext in BIN_EXT:
            res[repo]['binary'].append(rel)
        if ext in SCRIPT_EXT:
            res[repo]['script'].append(rel)
        low = fn.lower()
        if low == 'hooks.json' or (low in ('settings.json', 'plugin.json', 'settings.local.json') and '.claude' in dp.lower() + low):
            try:
                txt = open(p, encoding='utf-8', errors='ignore').read()
                if '"hooks"' in txt or low == 'hooks.json':
                    res[repo]['agent-hooks'].append(rel)
            except OSError:
                pass
        if low == 'package.json':
            try:
                scripts = json.load(open(p, encoding='utf-8', errors='ignore')).get('scripts', {}) or {}
                for k in ('preinstall', 'install', 'postinstall', 'prepare'):
                    if k in scripts:
                        res[repo]['npm-install-script'].append(f'{rel} [{k}: {str(scripts[k])[:120]}]')
            except Exception:
                pass
        if ext not in TEXT_EXT:
            continue
        try:
            if os.path.getsize(p) > 3_000_000:
                continue
            txt = open(p, encoding='utf-8', errors='ignore').read()
        except OSError:
            continue
        for name, rx in PATTERNS.items():
            if name == 'long-base64-blob' and ext not in CODE_EXT:
                continue
            m = rx.search(txt)
            if m:
                line = txt.count('\n', 0, m.start()) + 1
                res[repo][name].append(f'{rel}:{line}  {m.group(0)[:140]!r}')
        if ext in ('.md', '.mdx', '.txt', '.json', '.yml', '.yaml'):
            for name, rx in INJECTION.items():
                m = rx.search(txt)
                if m:
                    line = txt.count('\n', 0, m.start()) + 1
                    res[repo]['inj:' + name].append(f'{rel}:{line}  {m.group(0)[:140]!r}')

with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(res, f, indent=1)
summary = {r: {k: len(v) for k, v in d.items()} for r, d in sorted(res.items())}
for r, d in summary.items():
    print(r, d)
