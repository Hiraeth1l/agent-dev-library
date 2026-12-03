---
name: "clean-up-after-yourself"
description: "Stop every process you start and run local CI runners only while jobs need them. Use whenever you start anything that keeps running (dev server, watcher, test runner, Playwright or other browser, emulator, Docker container, background shell, local GitHub Actions runner), before ending any task, after pushing to a repo that uses a self-hosted runner, and for 'PC is slow' or 'clean up processes' requests."
---

# Clean up after yourself

When many agent sessions run on one PC, leftover servers, browsers and runners pile up until the machine crawls. Every process you start is yours to stop.

## While working
- Keep a list of what you start that keeps running (process id or name): dev servers, `--watch` builds, test runners, background shells, emulators, Docker containers, browsers.
- Prefer commands that exit on their own (one-off test runs, `--run`, `--once`) over watchers.
- Browsers: close Playwright with `browser_close` as soon as the check is done.

## Local CI runners: you run them yourself
Runners are off by default. Start one yourself, without asking, whenever your work needs it:
- After you push or open a PR in a repo whose workflows use `runs-on: self-hosted` (check `.github/workflows`), run in the background:
  `pwsh -File "<this skill>/scripts/runner.ps1" run <runner name or owner/repo>`
  It starts the runner, waits until the repo has no queued or running workflow runs, then stops it. Report the CI result.
- `runner.ps1 status` lists runners; `start` and `stop` exist for manual use. Runners are the configured folders under `$env:AGENT_RUNNERS_DIR` (default `~/runners`).
- Safety net: the housekeeping task also starts a runner when its repo has queued self-hosted jobs, so pushes from anywhere still get built.

## Before you finish a task (every task, not only at session end)
1. Stop everything on your list, including background shells you started.
2. Check nothing of yours is left: ports you opened (`Get-NetTCPConnection -State Listen`), browsers, `runner.ps1 status`.
3. Say in one line what you stopped, or that nothing was left running.

## Never
- Kill processes you didn't start, other agents' sessions, or the user's own apps and browsers, unless the user asks.
- Leave a runner, server or browser running "in case it's needed later". Start it again when it is.

## Automatic safety nets (Windows; set up once with `scripts/install.ps1`, no admin needed)
- Claude Code and Codex SessionEnd hook `session-end-cleanup.ps1`: when a session closes, it ends every process that session left behind (only its own process tree). Log: `~/.claude/logs/session-cleanup.log`.
- SessionStart hook `register-session.ps1` plus the `AgentHousekeeping` scheduled task (every 2 minutes, `housekeeping.ps1`): catches sessions that crashed or closed without their hook, and runs the runner autopilot. Log: `~/.agents/state/housekeeping.log`.
These fire when a session ends, so long-lived sessions still need the steps above.
