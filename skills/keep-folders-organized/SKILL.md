---
name: "keep-folders-organized"
description: "Decide where files and folders go before creating them, so agents stop scattering folders across drives. Use before creating any folder or file outside the current project (downloads, caches, tools, SDKs, datasets, scratch files, screenshots, logs, backups, VMs, runners), when installing anything, and for 'organize my drive', 'what is this folder' or 'clean up my folders' requests."
---

# Keep folders organized

Every new folder needs a home that already exists. If the machine has a layout file at `~/.agents/folder-layout.md`, it wins over the defaults below.

## Before you create anything outside the project
1. Find its category in the layout (below or in `~/.agents/folder-layout.md`).
2. Put it under that category's root, in a subfolder named after the project or tool (`<root>/<project>/...`).
3. Never create a new top-level folder on a drive, in the user's home folder or on the Desktop. If nothing fits, ask the user where it should go and add the answer to the layout file.
4. Prefer the tool's own setting over moving files later: point caches, SDKs and model folders at the layout with the tool's config or an environment variable.

## Default layout (when there's no layout file)
| Category | Where |
|---|---|
| Code repos | `<dev drive>/GitHub/<repo>` |
| SDKs, compilers, runtimes | `<dev drive>/toolchains/<name>` |
| Package and build caches, model downloads | `<dev drive>/caches/<tool>` |
| Standalone apps you installed for work | `<dev drive>/Tools/<app>` |
| Project data, datasets, media | `<dev drive>/data/<project>` |
| VMs, WSL disks | `<dev drive>/vms/<name>` |
| Backups | `<dev drive>/backups/<what>-<yyyy-mm-dd>` |
| Scratch: screenshots, logs, test output, diffs | your session's scratchpad first; otherwise `<dev drive>/tmp/<project>/` |
| CI runners | `<dev drive>/runners/<repo>` |

## Scratch and temporary files
- Use the session scratchpad when you have one. Otherwise `tmp/<project>/`, never loose files in `tmp/` itself.
- Delete your scratch files when the task is done, unless the user wants to keep them (then move them into the project or `data/<project>`).
- Never leave secrets (`.env` copies, tokens, exported sessions) in scratch folders. Delete them as soon as they've been used.

## Never touch
Windows-managed folders (`Program Files`, `WpSystem`, `Recovery`, `System Volume Information`, `$RECYCLE.BIN`, `Windows`), other user profiles, and anything another program points at, without checking first.

## Moving existing folders (only with the user's OK)
1. Find what points at the folder first: environment variables (user and machine), tool configs (`.npmrc`, `.cargo/config.toml`, Gradle, Android Studio, vcpkg, WSL registrations, scheduled tasks, shortcuts).
2. Show the user a plan: folder, size, what uses it, where it goes, what needs updating, and anything that looks deletable (with the reason).
3. Move one folder at a time, update every reference, then check the tool still works before the next.
4. Prefer moving over deleting. Never delete without the user's explicit OK, and never empty the Recycle Bin.
