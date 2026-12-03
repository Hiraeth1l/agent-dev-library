# On-demand local GitHub Actions runner: start it only when a job needs it, stop it when the jobs are done.
#   runner.ps1 status                     list runners and whether each is running
#   runner.ps1 start  <name|owner/repo>   start in the background (no admin needed)
#   runner.ps1 stop   <name|owner/repo>   stop it and its job processes
#   runner.ps1 run    <name|owner/repo>   start, wait until the repo has no queued or running workflow runs, then stop
#   runner.ps1 autopilot                  start (in the background) any runner whose repo has queued self-hosted jobs
# Runners are the folders under $env:AGENT_RUNNERS_DIR (default ~/runners) that hold a configured runner (.runner file).
param([Parameter(Position = 0)][ValidateSet('status', 'start', 'stop', 'run', 'autopilot')][string]$Action = 'status',
      [Parameter(Position = 1)][string]$Target, [int]$TimeoutMinutes = 90)
$Root = if ($env:AGENT_RUNNERS_DIR) { $env:AGENT_RUNNERS_DIR } else { Join-Path $HOME 'runners' }
if (-not (Test-Path $Root)) { if ($Action -ne 'autopilot') { "No runners folder at $Root" }; exit 0 }

function Get-Runners {
    Get-ChildItem $Root -Directory | Where-Object { Test-Path "$($_.FullName)\.runner" } | ForEach-Object {
        $cfg = (Get-Content "$($_.FullName)\.runner" -Raw -Encoding utf8).TrimStart([char]0xFEFF) | ConvertFrom-Json
        $repo = $cfg.gitHubUrl -replace '^https://github.com/', ''
        $dir = $_.FullName
        $listener = Get-CimInstance Win32_Process -Filter "Name='Runner.Listener.exe'" | Where-Object { $_.ExecutablePath -like "$dir\*" }
        [pscustomobject]@{ Name = $_.Name; Repo = $repo; Dir = $dir; Running = [bool]$listener; Pids = @($listener.ProcessId) }
    }
}
function Find-Runner($t) {
    $r = Get-Runners | Where-Object { $_.Name -eq $t -or $_.Repo -eq $t -or $_.Repo -like "*/$t" }
    if (-not $r) { throw "No runner for '$t'. Known: $((Get-Runners).Name -join ', ')" }
    $r | Select-Object -First 1
}
function Stop-Tree([int]$id) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$id" | ForEach-Object { Stop-Tree $_.ProcessId }
    Stop-Process -Id $id -Force -ErrorAction SilentlyContinue
}
function Start-Runner($r) {
    if ($r.Running) { "$($r.Name) already running"; return }
    $svc = Get-Service "actions.runner.*" -ErrorAction SilentlyContinue | Where-Object { $_.Name -like "*$($r.Name)*" -and $_.Status -eq 'Running' }
    if ($svc) { "$($r.Name) is already running as a Windows service ($($svc.Name))"; return }
    $p = Start-Process -FilePath "$($r.Dir)\run.cmd" -WorkingDirectory $r.Dir -WindowStyle Hidden -PassThru
    Set-Content "$($r.Dir)\.agent-runner.pid" $p.Id
    for ($i = 0; $i -lt 30 -and -not (Find-Runner $r.Name).Running; $i++) { Start-Sleep 2 }
    "$($r.Name) started for $($r.Repo) (pid $($p.Id))"
}
function Stop-Runner($r) {
    $pidFile = "$($r.Dir)\.agent-runner.pid"
    if (Test-Path $pidFile) { Stop-Tree ([int](Get-Content $pidFile)); Remove-Item $pidFile }
    (Find-Runner $r.Name).Pids | Where-Object { $_ } | ForEach-Object { Stop-Tree $_ }
    "$($r.Name) stopped"
}
function Get-ActiveRuns($repo) {
    $n = 0
    foreach ($s in 'queued', 'in_progress', 'waiting', 'pending') {
        $n += [int](gh run list -R $repo --status $s --limit 50 --json databaseId --jq 'length' 2>$null)
    }
    $n
}

function Test-NeedsRunner($repo) {
    $ids = gh api "repos/$repo/actions/runs?status=queued&per_page=20" --jq '.workflow_runs[].id' 2>$null
    foreach ($id in $ids) {
        $hit = gh api "repos/$repo/actions/runs/$id/jobs" --jq '[.jobs[] | select(.status=="queued") | .labels | index("self-hosted")] | map(select(. != null)) | length' 2>$null
        if ([int]$hit -gt 0) { return $true }
    }
    $false
}

switch ($Action) {
    'autopilot' {
        foreach ($r in Get-Runners) {
            if ($r.Running -or -not (Test-NeedsRunner $r.Repo)) { continue }
            Start-Process pwsh -ArgumentList '-NoProfile', '-NonInteractive', '-File', "`"$PSCommandPath`"", 'run', $r.Name -WindowStyle Hidden
            "started $($r.Name) for queued jobs in $($r.Repo)"
        }
    }
    'status' { Get-Runners | Format-Table Name, Repo, Running -AutoSize | Out-String -Width 200 }
    'start' { Start-Runner (Find-Runner $Target) }
    'stop' { Stop-Runner (Find-Runner $Target) }
    'run' {
        $r = Find-Runner $Target
        Start-Runner $r
        $deadline = (Get-Date).AddMinutes($TimeoutMinutes); $idle = 0
        try {
            while ((Get-Date) -lt $deadline) {
                Start-Sleep 30
                if ((Get-ActiveRuns $r.Repo) -eq 0) { if (++$idle -ge 2) { break } } else { $idle = 0 }
            }
            if ($idle -lt 2) { "timed out after $TimeoutMinutes minutes with runs still active" }
            else { "no queued or running workflow runs left for $($r.Repo)" }
        } finally { Stop-Runner $r }
    }
}
