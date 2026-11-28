# Master prompt

Paste this at the start of a task in Claude Code, Codex, Cursor or any agent that can read files. Replace `<library folder>` with where you cloned this repo. If you installed the skill from `skills/agent-dev-library`, the agent loads it on its own and this prompt just makes sure.

```
Use my dev library at <library folder> for this task. Read its AGENTS.md first and follow it: grep VAULT_INDEX.md, open only the best 1-3 matches, prefer the tool maker's own repo, and copy rather than install. For anything version-sensitive, make sure you use the latest version: run `python tools/library.py check` (and `update` if it's behind) for the repos you use, or read them on GitHub, and confirm against the vendor's current docs. Ask me before using anything marked WARNING, any hook or any community skill. Before you build, tell me which library items you'll use. When you finish, list every one you used by path with the version or date, or say why you used none.

Task:
```

Chat apps without file access (ChatGPT, claude.ai): attach `VAULT_INDEX.md` and ask which repos to use.
