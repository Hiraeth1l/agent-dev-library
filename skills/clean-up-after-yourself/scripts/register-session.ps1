# SessionStart hook (Claude Code and Codex): records this agent session's process so housekeeping.ps1
# can end anything it leaves behind if the session exits without its own clean-up (Codex, crashes).
$ErrorActionPreference = 'SilentlyContinue'
$all = @{}; Get-CimInstance Win32_Process | ForEach-Object { $all[[int]$_.ProcessId] = $_ }
$cur = $all[[int]$PID]
while ($cur) {
    $parent = $all[[int]$cur.ParentProcessId]
    if (-not $parent -or $parent.ProcessId -eq $cur.ProcessId) { exit 0 }
    if ($parent.Name -in 'claude.exe', 'codex.exe') {
        $dir = Join-Path $HOME '.agents\state\sessions'
        New-Item -ItemType Directory -Force $dir | Out-Null
        @{ pid = [int]$parent.ProcessId; agent = $parent.Name; started = $parent.CreationDate.ToString('o') } |
            ConvertTo-Json -Compress | Set-Content (Join-Path $dir "$($parent.ProcessId).json")
        exit 0
    }
    $cur = $parent
}
exit 0
