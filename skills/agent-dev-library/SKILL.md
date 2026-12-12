---
name: agent-dev-library
description: "Curated library of 530 vetted GitHub repos for AI coding agents: agent skills, official vendor docs and SDKs, starters, icons and fonts, design systems, marketing and SEO, business integrations (Sage, Xero, QuickBooks, payments, WhatsApp, Microsoft 365, Google Workspace), product data, product photography, IT support, cert study and game dev. Use before starting a project or feature, choosing a library, starter, skill or asset, or doing marketing, integration, product-data, IT-support, study or game work. Skip for small fixes."
---

# Agent Dev Library

The library is the folder that holds `VAULT_INDEX.md` and `AGENTS.md`. If you don't know where it is, ask the user (a common place is `~/agent-dev-library`).

1. Read the library's `AGENTS.md` and follow it.
2. Grep `VAULT_INDEX.md` with 2-4 related words; pick the best 1-3 matches. Don't download the whole library: read single files on GitHub, or fetch one repo with `python tools/library.py restore --filter "<owner/repo>"`, then scan it (`python -I tools/scan.py "<repo folder>" report.json`) before using it: downloads are unscanned upstream code.
3. For anything version-sensitive, use the latest version: `python tools/library.py check --filter "<owner/repo>"`, then `update` if it's behind (or read the repo on GitHub), and confirm against the vendor's current docs.
4. Stop and ask before using anything marked `WARNING:`, any hook or any community skill. Never run installers or programs from the library.
5. Before building, name the library items you'll use; when done, list every one by path with the version or date.
