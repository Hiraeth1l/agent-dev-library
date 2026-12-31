# Agent Dev Library

A curated map of 532 GitHub repos that make AI coding agents (Claude Code, Codex, Cursor, Copilot and others) better at real work. It covers about 8,400 ready-made agent skills, official guidance and SDKs from the companies that make the tools, starter projects, icons and fonts, design systems, marketing and SEO, business integrations, finance modelling, product data, IT support, certification study and game development.

The repos themselves stay on GitHub. This repo has an index your agent can search, rules that tell it how to use the library safely, and a script that downloads the repos and keeps them up to date. Every repo was checked on GitHub and virus-scanned when it was added. What you download is upstream's newest version, which nobody has scanned yet, so scan it before trusting it (see [SECURITY.md](SECURITY.md)).

## Quick start

```bash
git clone https://github.com/Hiraeth1l/agent-dev-library.git
```

That's about 1 MB. You don't download the 532 repos up front: your agent searches the index and fetches only what a task needs, either by reading files on GitHub or by downloading a single repo (`python tools/library.py restore --filter "owner/repo"`). If you want whole folders offline anyway, `restore --filter "Business Integrations"` grabs a folder and plain `restore` grabs everything (about 50 GB). After a big restore, `python tools/library.py dedupe` hides the identical copies of files that several repos share (about 9% of files) and records where the kept copy is in `data/duplicates.json`. You need Python 3.12+ and git.

Then paste this at the start of a task, with `<folder>` set to where you cloned it:

```
Use the dev library at <folder>: follow its AGENTS.md. Search VAULT_INDEX.md, fetch only the repos you need, use their latest version, scan anything you download with tools/scan.py before using it, ask me before anything marked WARNING, and list what you used.

Task:
```

To skip pasting, copy `skills/agent-dev-library` into `~/.claude/skills/` (Claude Code) or `~/.agents/skills/` (Codex), or add a line to your global `CLAUDE.md` / `AGENTS.md` saying to follow `<folder>/AGENTS.md` when starting a project or choosing a library, starter, skill or asset.

## Skills included

Copy any folder from `skills/` into `~/.claude/skills/` (Claude Code) or `~/.agents/skills/` (Codex):

| Skill | What it does |
|---|---|
| `agent-dev-library` | Makes the agent use this library: search the index, fetch only what it needs, use the latest version |
| `clean-up-after-yourself` | Agents stop every server, watcher, browser and runner they start; local GitHub Actions runners start only while jobs are queued and stop when done. On Windows, `scripts/install.ps1` (no admin) adds session-end clean-up hooks for Claude Code and Codex and a small scheduled task that catches crashed sessions |
| `keep-folders-organized` | Agents put new folders in a fixed layout instead of scattering them across drives; optional per-machine layout in `~/.agents/folder-layout.md` |
| `product-photo-studio` | Studio-grade product photos with ChatGPT, Gemini or local tools without changing the product, plus ready ChatGPT Project instructions |

## What's new (December 2026)

- **Business questions:** [a map of 20 topics](00%20Glossary/BUSINESS_TOPICS_MAP.md) (revenue, pricing, retention, legal, ad waste, continuity and more) with the best library items for each, plus 11 short sourced guides in `00 Glossary/business-guides`.
- **Finance skills:** Anthropic's official finance pack (`01 AI Skills & Agents/anthropics - financial-services`), 112 skills: DCF, LBO, three-statement models, comparable companies, equity research, investment banking, private equity and statement checks.
- **Game dev:** physics (Jolt), pathfinding (Recast & Detour), particle effects (Effekseer), mesh optimising (meshoptimizer), animation (ozz-animation), noise for terrain (FastNoiseLite), rendering (bgfx), and for Godot: Terrain3D, Voxel Tools and Material Maker.
- **Save tokens:** RTK, Graphify and Ponytail, with a guide below.
- **Agents:** OpenAI's official plugins, AWS's CLI Agent Orchestrator, OpenAI's Codex plugin for Claude Code (second-opinion reviews), Vercel's skills CLI (find-skills), and official MCP servers for Apify (social and web scraping) and Excalidraw (diagrams).
- **Design and media:** Unslop (makes AI-made UI look hand-designed), GSAP (web animation), Puppeteer (HTML to images and PDFs), Whisper and Handy (speech to text), 3D Model Anything (room scans to 3D web scenes).
- **More agents:** Paperclip (runs a whole team of AI agents; sandbox only, see its warning) and Notion's official MCP server.
- **Agent skills:** Planning with Files (keeps the agent's plan in markdown so it survives `/clear`) and Prompt Master (writes prompts for a specific AI tool).
- **Free alternatives to paid tools:** OpenSEO (Semrush/Ahrefs, needs a DataForSEO key), AppFlowy (Notion), OpenProject (Asana/Jira), OpenWhispr (voice dictation) and Cap (Loom).
- **3D and video:** AutoRemesher (heavy meshes to clean quads), xatlas (UV unwrapping), 28 Blender agent skills, and Huashu Motion (agent-made launch films).

## Save tokens

Three tools in the library make agents cheaper to run. Use them together:

| Tool | What it saves |
|---|---|
| [RTK](https://github.com/rtk-ai/rtk) | Compresses shell output before the agent reads it. On the maintainer's machine: 34% fewer tokens across 21,700 commands (`rtk gain` shows yours) |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Turns a codebase into a knowledge graph the agent queries instead of re-reading files. Worth it on big or long-running projects, not small ones |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Makes the agent write the smallest complete change, so less code is written and reviewed |

Each has hooks or an installer: read [SECURITY.md](SECURITY.md) and its warning line in the index first, install from a tagged release, and keep it updated.

## Always the latest version

Downloaded repos are snapshots, and Microsoft, Android, Apple and the payment APIs change their platforms all the time.

Every Monday a GitHub Action re-reads each repo's last push, latest release, stars, licence and status, picks up renamed and archived projects, and rebuilds `VAULT_INDEX.md`. On your machine, `python tools/library.py check` lists local copies that are behind and `update` pulls the latest version (both take `--filter`). The agent rules make agents do this for anything version-sensitive, check the vendor's own docs as well, and say which version they relied on.

## What's inside

| Folder | Repos | What it is |
|---|---|---|
| 01 AI Skills & Agents | 107 | Skills, agents, slash commands, MCP servers and prompt guides. `Official Vendors` has skills published by the tool makers (Vercel, Supabase, Stripe, Expo, Microsoft, Google, Cloudflare and more); `Standards & Directories` has the skill and MCP specs and curated lists |
| 02 Starter Kits | 21 | Project templates: SaaS, web and UI, mobile, backend and desktop |
| 03 Assets | 10 | Icons, fonts, logos and emoji, mostly free for commercial use |
| 04 Reference Lists | 23 | The big "awesome" lists, free books, system design and roadmaps |
| 05 Platforms | 33 | Android, iOS and macOS, Windows desktop and cross-platform desktop |
| 06 Java | 6 | Design patterns, algorithms, Spring samples and tutorials |
| 07 Games | 90 | Engines, Unity, Godot, Unreal, Minecraft and ARK modding, game audio tools, procedural maps, game-dev agent skills and studio source releases |
| 08 UX & UI Design | 18 | Design systems, design resources and design-taste agent skills (UI UX Pro Max, Impeccable, Taste, Hallmark, diagram design, Anatomy) and animation libraries (Anime.js, GSAP) |
| 09 Popular Stacks | 53 | .NET and Windows, Cloudflare, Flutter, local AI, media and AI video (HyperFrames, OpenMontage, FFmpeg, explainer and launch-video skills), Node and NestJS, Python and FastAPI, remote desktop and telephony, Rust and Tauri, security, testing (Puppeteer), speech-to-text (Whisper, Handy) |
| 10 Marketing & Growth | 83 | Marketing, ads, sales and social media growth (YouTube, Instagram and TikTok agent skills, viral hook formulas, Shorts clipping, YouTube API samples and MCP, the open-source X ranking algorithm): marketing and SEO agent skills, official ad and analytics SDKs, MCP servers and samples (Google Ads, Google Analytics, Merchant Center, Performance Max, Meta Marketing API and Conversions API, Messenger and Instagram messaging, Microsoft Clarity, TikTok, Pinterest), marketing mix modelling, an ad-creative agent, open-source CRMs and lead generation, session replay and analytics (PostHog, Snowplow), Meta Ad Library, landing-page builders (GrapesJS, Puck), chat funnels and booking (Typebot, Cal.com), notifications (Novu), Klaviyo, email and growth apps, startup guides |
| 11 Business Integrations | 33 | Official SDKs, API specs and MCP servers: Sage (Sage 300 SDK, SData 2.0, Intacct), Xero, QuickBooks, Payfast, Stripe, WooCommerce, Shopify, Medusa, WhatsApp, Twilio, Microsoft Graph, Google Workspace, Zapier, Activepieces and the APIs.guru directory of public API specs |
| 12 Product Data & Attributes | 4 | Shopify's standard product taxonomy, Akeneo PIM, GS1 barcode and traceability tools |
| 13 IT Support & Study | 27 | Microsoft's support article library (Outlook, Exchange, Windows, Intune), Intune and Microsoft 365 admin tools, Android and iPhone debugging, Microsoft certification labs (AZ-104, MD-102, SC-900, SC-200), CompTIA A+, Security+ and Linux+ notes, security courses and interview prep |
| 14 Product Images | 22 | Studio-grade product photos from ordinary shots: official image generation and editing guides and models (OpenAI and Gemini cookbooks, Google GenMedia studio, FLUX.2, Qwen-Image), background removal (rembg, BiRefNet-style models, Bria RMBG), relighting and shadows (IC-Light, libcom), cleanup and upscaling (ComfyUI inpaint nodes with LaMa, Upscayl), ComfyUI workflows, and web export (sharp, imgproxy, ImageMagick) |

Each line of [VAULT_INDEX.md](VAULT_INDEX.md) gives a repo's name, path, GitHub name, stars, licence, language, last push, latest release, size, number of agent skills, topics, description and any warning.

## Safety

Read [SECURITY.md](SECURITY.md) before installing anything from the library. In short: 83 repos carry a `WARNING` in the index (agent hooks, skills that switch off permission prompts, admin tools, archived projects). Agents are told to stop and ask before using those, and never to run installers or programs from the library.

## The script

```
python tools/library.py check    [--filter REGEX]   which local copies are behind upstream
python tools/library.py update   [--filter REGEX]   pull the latest version of local copies
python tools/library.py restore  [--filter REGEX]   download repos you don't have yet
python tools/library.py refresh                     re-read GitHub data for every repo (set GITHUB_TOKEN)
python tools/library.py stats                       recount files, size and skills of local copies
python tools/library.py index                       rebuild VAULT_INDEX.md from data/repos.json
python -I tools/scan.py <folder> <report.json>      static safety scan of downloaded repos
```

On Windows, a few repos contain file names Windows can't store (for example a `:`). The script renames those files instead of failing.

## Suggest a repo

Open an issue with the repo, the folder it belongs in and why it helps agents. Preference goes to official vendor repos, actively maintained projects and anything with real agent skills.

## Licence

The index, rules and tools in this repo are MIT licensed. Every listed repo keeps its own licence (shown in the index; `-` or `NOASSERTION` means check the repo before reusing its code). This project is not affiliated with any of the listed companies.
