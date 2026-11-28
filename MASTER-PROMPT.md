# Master prompt

Paste this at the start of a task (Claude Code, Codex, Cursor or any agent that can read files). Replace `<folder>` with where you cloned this repo.

```
Use the dev library at <folder>: follow its AGENTS.md. Search VAULT_INDEX.md, fetch only the repos you need, use their latest version, ask me before anything marked WARNING, and list what you used.

Task:
```

You don't need to download the whole library first. The agent reads the index and fetches just the repos the task needs.

If you installed the skill from `skills/agent-dev-library`, the agent does this on its own and the prompt only makes sure. Chat apps without file access (ChatGPT, claude.ai): attach `VAULT_INDEX.md` and ask which repos to use.
