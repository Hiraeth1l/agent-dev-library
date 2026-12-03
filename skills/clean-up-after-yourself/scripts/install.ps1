# One-time setup on Windows (no admin needed). Safe to re-run.
#  - Claude Code: SessionStart hook registers the session, SessionEnd hook cleans it up (~/.claude/settings.json)
#  - Codex: SessionStart hook registers the session (~/.codex/hooks.json); housekeeping cleans up after it closes
#  - Scheduled task "AgentHousekeeping" runs housekeeping.ps1 every 2 minutes (leftovers + runner autopilot)
$ErrorActionPreference = 'Stop'
$here = Split-Path $PSCommandPath
$reg = "pwsh -NoProfile -NonInteractive -File `"$here\register-session.ps1`""
$end = "pwsh -NoProfile -NonInteractive -File `"$here\session-end-cleanup.ps1`""

function Add-Hook($file, $event, $command, $timeout) {
    if (-not (Test-Path $file)) { '{}' | Set-Content $file }
    $j = Get-Content $file -Raw | ConvertFrom-Json -AsHashtable
    if (-not $j.hooks) { $j.hooks = @{} }
    if (-not $j.hooks[$event]) { $j.hooks[$event] = @(@{ hooks = @() }) }
    $exists = $j.hooks[$event] | ForEach-Object { $_.hooks } | Where-Object { $_.command -eq $command }
    if ($exists) { return "$event hook already in $file" }
    $j.hooks[$event][0].hooks += @{ type = 'command'; command = $command; timeout = $timeout }
    Copy-Item $file "$file.bak-agent-hooks" -Force
    $j | ConvertTo-Json -Depth 20 | Set-Content $file -Encoding utf8NoBOM
    "added $event hook to $file"
}

if (Test-Path "$HOME\.claude") {
    Add-Hook "$HOME\.claude\settings.json" 'SessionStart' $reg 15
    Add-Hook "$HOME\.claude\settings.json" 'SessionEnd' $end 30
}
if (Test-Path "$HOME\.codex") { Add-Hook "$HOME\.codex\hooks.json" 'SessionStart' $reg 15 }

$action = New-ScheduledTaskAction -Execute 'conhost.exe' -Argument "--headless pwsh -NoProfile -NonInteractive -File `"$here\housekeeping.ps1`""
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes 2)
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 10)
Register-ScheduledTask -TaskName 'AgentHousekeeping' -Action $action -Trigger $trigger -Settings $settings -Description 'Ends processes left by closed AI agent sessions and starts local CI runners only when jobs are queued.' -Force | Out-Null
'scheduled task AgentHousekeeping runs every 2 minutes'
