# Ends every process the closing agent session left behind: dev servers, watchers, test runners,
# Playwright browsers, local CI runners, MCP servers. Only touches descendants of the session's own
# claude.exe/codex.exe, never anything else on the PC. Log: ~/.claude/logs/session-cleanup.log
param([switch]$DryRun, [int]$SessionPid = 0)
$ErrorActionPreference = 'SilentlyContinue'
$all = Get-CimInstance Win32_Process
$byId = @{}; $all | ForEach-Object { $byId[[int]$_.ProcessId] = $_ }

# Find this session: the nearest claude.exe / codex.exe above the hook process.
$chain = @{}
$cur = $byId[[int]$PID]
while ($cur -and -not $SessionPid) {
    $chain[[int]$cur.ProcessId] = $true
    $parent = $byId[[int]$cur.ParentProcessId]
    if (-not $parent -or $parent.ProcessId -eq $cur.ProcessId) { break }
    if ($parent.Name -in 'claude.exe', 'codex.exe') { $SessionPid = [int]$parent.ProcessId; $chain[$SessionPid] = $true; break }
    $cur = $parent
}
if (-not $SessionPid) { exit 0 }

# Collect descendants, children before grandchildren.
$kids = @{}; $all | ForEach-Object { $k = [int]$_.ParentProcessId; if (-not $kids[$k]) { $kids[$k] = @() }; $kids[$k] += $_ }
$found = [System.Collections.Generic.List[object]]::new()
$queue = [System.Collections.Generic.Queue[int]]::new(); $queue.Enqueue($SessionPid)
while ($queue.Count) {
    foreach ($c in $kids[$queue.Dequeue()]) {
        if ($chain[[int]$c.ProcessId] -or $c.ProcessId -eq $PID) { continue }
        # Leave other SessionEnd hooks (they start at the same moment) and the knowledge-vault hook alone, with their children.
        if ($c.CreationDate -gt (Get-Date).AddSeconds(-20) -or $c.CommandLine -match 'continuity\.py') { continue }
        $found.Add($c); $queue.Enqueue([int]$c.ProcessId)
    }
}
[array]::Reverse($found)  # deepest first, so parents don't respawn children
$mb = [int](($found | Measure-Object WorkingSetSize -Sum).Sum / 1MB)
$names = ($found | Group-Object Name | ForEach-Object { "$($_.Name)x$($_.Count)" }) -join ' '
if ($DryRun) { "session $SessionPid would end $($found.Count) processes ($mb MB): $names"; exit 0 }
foreach ($p in $found) { Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue }
Remove-Item (Join-Path $HOME ".agents\state\sessions\$SessionPid.json") -ErrorAction SilentlyContinue
$log = Join-Path $HOME '.claude\logs\session-cleanup.log'
New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
Add-Content $log ("{0:yyyy-MM-dd HH:mm:ss} session {1}: ended {2} processes ({3} MB): {4}" -f (Get-Date), $SessionPid, $found.Count, $mb, $names)
exit 0
