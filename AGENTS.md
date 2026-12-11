# AGENTS.md

This file provides guidance to coding agents (Claude Code, Codex and others) when working with code in this repository.

## What this repo is

The Django Software Foundation's Annual Impact Reports. Each year is one Markdown file that builds into one self-contained HTML page, which is then pasted into a flatpage on djangoproject.com at `/foundation/reports/<year>/`. `README.md` is the full reference for the Markdown format and the present-mode keys; read it before you edit a `report.md`.

## Commands

```
just setup                    # clone (or pull) the minutes and working groups repos into upstream/
just report 2026              # build 2026/2026-annual-impact-report.html from 2026/report.md
just report                   # build every year that has a report.md
just releases 2025 2026       # count Django releases by year from PyPI
just push 2026 cookies.txt    # replace the content of the live flatpage, then verify it
```

- `/setup` is the same step as an agent command (`.claude/commands/setup.md`). Run it at the start of a session that reads the minutes, so `upstream/` is current.
- `build_report.py` is a `uv` script with inline dependencies (`uv run scripts/build_report.py 2026`). The other scripts use only the standard library.
- There are no tests and no linter. The check for a change is a clean `just report <year>`; the build exits with a message on any format error (unclosed block, unknown block, text outside a block, slide without a heading, template placeholder without a value).
- `just push` writes to djangoproject.com with a logged-in admin cookie jar. Run it only when asked. `cookies*.txt` and `.envrc` are gitignored.

## How the build works

`<year>/report.md` → `scripts/build_report.py` → `<year>/<year>-annual-impact-report.html`

1. YAML front matter supplies the values for the `{{...}}` placeholders in `template/template.html` (`title`, `description`, `url`, `image`, `image_alt`, `copyright`). A placeholder with no value stops the build.
2. The body is parsed into a tree of `:::` blocks. Nesting depth is the number of colons, and a block closes on a line with the same number of colons it opened with. Everything must be inside a block; only HTML comments are allowed at the top level.
3. `render_block` turns each block kind (`cover`, `contents`, `slide`, `divider`, `div`, `metrics`, `profiles`, `member`, `html`) into HTML. Block arguments use one syntax everywhere: `#id .class key="value" word`. A new block kind is a new branch in `render_block` plus a line in the README's Slides section.
4. Text inside a block is CommonMark through markdown-it-py with raw HTML on. A `{#id .class}` line on its own applies to the next block; `{.class}` right after a link applies to the link.
5. The Contents slide is built last, from the rendered `<section>` elements, and skips `member-*` slides.
6. The page is written with CRLF line endings, to match what the flatpage admin stores. `push_flatpage.py` normalises line endings before it compares local and live content.

`template/template.html` holds all CSS and all present-mode JavaScript (control bar, command palette, keyboard shortcuts, `#present/<id>` URLs). It is shared by every year, so a change there needs a rebuild of every year.

## Rules that are easy to break

- Edit `report.md` or the templates, never the built HTML. The built HTML is committed, so rebuild and commit both together.
- 2024 is published and is never rebuilt. `2024/published.html` is the page as served, `2024/published.md` is a reference conversion only, and the build script refuses years up to 2024.
- Slide ids are public anchors and present-mode URLs. The highlights slide must keep its `{#highlights-q1}` … ids, because present mode splits that slide into one slide per quarter by those ids.
- `push_flatpage.py` resubmits every other admin form field as it found it, so a login-only page stays login-only. Keep that behaviour. The flatpage ids are in its `FLATPAGES` map (2025 is 288, 2026 is 289); a new year needs a new entry.

## Source material

- Board and Steering Council minutes and working group charters are not in this repo. `just setup` clones `django/dsf-minutes`, `django/steering-council` and `django/dsf-working-groups` into `upstream/` (gitignored). Read board minutes at `upstream/dsf-minutes/<year>/`, Steering Council minutes at `upstream/steering-council/meetings/<year>/` (from 2025), and charters at `upstream/dsf-working-groups/active/`. For working group changes in a year, use `git log --since` in that clone; merge dates can trail the board vote.
- `<year>/notes.md` holds the highlights pulled from those minutes, by quarter, and a Working groups section. Each item cites its minutes with a GitHub URL (`https://github.com/django/dsf-minutes/blob/main/<year>/<date>.md`), not a local path. Keep that form for new items.
- `2026/report-notes.md` holds details cut from the 2025 report and 2026 facts from the board doc. `2025/draft/` is a copy of the first 2025 draft; Drive is the source. The README's Planning docs section links the Google Docs.
- `<!-- TODO: ... -->` comments in `report.md` carry through to the built page and mark open items (photos, rights, figures).
