# Runs every few minutes from a scheduled task (install.ps1 sets it up). Two jobs:
#  1. Sessions registered by register-session.ps1 that have ended: end every process they left behind.
#     Only processes whose parent was that session and that started after it, so a reused process id is never hit.
#  2. Runner autopilot: start a local GitHub Actions runner when its repo has queued self-hosted jobs.
#     The runner stops itself once the jobs are done (runner.ps1 run).
param([switch]$DryRun)
$ErrorActionPreference = 'SilentlyContinue'
$here = Split-Path $PSCommandPath
$state = Join-Path $HOME '.agents\state'
$log = Join-Path $state 'housekeeping.log'
New-Item -ItemType Directory -Force (Join-Path $state 'sessions') | Out-Null
function Write-Log($m) { if ($DryRun) { $m } else { Add-Content $log ("{0:yyyy-MM-dd HH:mm:ss} {1}" -f (Get-Date), $m) } }

$all = Get-CimInstance Win32_Process
$byId = @{}; $kids = @{}
foreach ($p in $all) { $byId[[int]$p.ProcessId] = $p; $k = [int]$p.ParentProcessId; if (-not $kids[$k]) { $kids[$k] = @() }; $kids[$k] += $p }

foreach ($f in Get-ChildItem (Join-Path $state 'sessions') -Filter *.json) {
    $s = Get-Content $f.FullName -Raw | ConvertFrom-Json
    $started = [datetime]$s.started
    $live = $byId[[int]$s.pid]
    if ($live -and [math]::Abs(($live.CreationDate - $started).TotalSeconds) -lt 2) { continue }  # still running
    $left = [System.Collections.Generic.List[object]]::new()
    $queue = [System.Collections.Generic.Queue[int]]::new(); $queue.Enqueue([int]$s.pid)
    while ($queue.Count) {
        foreach ($c in $kids[$queue.Dequeue()]) {
            if ($c.CreationDate -lt $started -or $c.CommandLine -match 'continuity\.py') { continue }
            $left.Add($c); $queue.Enqueue([int]$c.ProcessId)
        }
    }
    if ($left.Count) {
        [array]::Reverse($left)
        if (-not $DryRun) { $left | ForEach-Object { Stop-Process -Id $_.ProcessId -Force } }
        $names = ($left | Group-Object Name | ForEach-Object { "$($_.Name)x$($_.Count)" }) -join ' '
        Write-Log "ended $($left.Count) leftovers of closed $($s.agent) session $($s.pid): $names"
    }
    if (-not $DryRun) { Remove-Item $f.FullName }
}

$auto = & (Join-Path $here 'runner.ps1') autopilot
if ($auto) { Write-Log ($auto -join '; ') }
if (-not $DryRun -and (Test-Path $log) -and (Get-Item $log).Length -gt 1MB) { Get-Content $log -Tail 2000 | Set-Content $log }
