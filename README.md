# DSF Annual Impact Reports

The Django Software Foundation's Annual Impact Reports, one folder per year. Each report is a page on djangoproject.com at `/foundation/reports/<year>/`.

## Layout

```
2024/                published.html: the 2024 page as served on djangoproject.com
                     published.md: the same page as Markdown, for reference only
2025/  2026/         report.md: the Markdown source of the report
                     <year>-annual-impact-report.html: the page built from report.md
                     notes.md: highlights from the board and Steering Council minutes
2025/review.md       review of the first 2025 draft
2025/draft/          Ryan's first 2025 draft (Markdown and PDF), copied from Drive
2026/report-notes.md details cut from the 2025 report and 2026 facts from the board doc
upstream/            clones of the minutes and working groups repos, from `just setup` (gitignored)
template/            template.html and cover.html, shared by every year
scripts/             build_report.py, push_flatpage.py, pypi_releases_by_year.py
AGENTS.md            notes for coding agents
.claude/commands/    agent commands: /setup
```

The board and Steering Council minutes are not in this repo. See [Minutes and working groups](#minutes-and-working-groups).

## Setup

You need [just](https://just.systems), [uv](https://docs.astral.sh/uv/) and git.

`just setup` clones the board and Steering Council minutes repos and the working groups repo into `upstream/`, or pulls them if they exist. Run it once after you clone this repo, and again when you want new minutes. It is safe to run at any time.

With a coding agent, `/setup` does the same and reports the newest minutes in each repo. The command is in `.claude/commands/setup.md`, and `AGENTS.md` has the notes for agents: commands, how the build works, and the rules that are easy to break.

## Build

`just report 2026` (or `uv run scripts/build_report.py 2026`) builds `2026/2026-annual-impact-report.html` from `2026/report.md`. `just report` with no year builds every year that has a `report.md`. Edit the Markdown, not the HTML. A change made straight in the HTML is lost on the next build.

- `template/template.html` holds the page head, styles, present and print mode, and footer. Values in `{{...}}` come from the front matter at the top of each `report.md`.
- `template/cover.html` is the cover slide. `::: cover` drops it in, along with any TODO comment inside the block.

`just releases 2025 2026` counts Django releases by year from PyPI, for the "by the numbers" stats.

## Publish

The pages are flatpages on djangoproject.com, login-only until the board publishes them: 2025 is [flatpage 288](https://www.djangoproject.com/admin/flatpages/flatpage/288/change/) and 2026 is [flatpage 289](https://www.djangoproject.com/admin/flatpages/flatpage/289/change/), both with the `flatpages/empty.html` template.

While a report is a draft, its front matter has `wip: true`. The build then adds a fixed DRAFT · WIP label to every slide, in page view, present mode and print. Delete the `wip` line and rebuild when the board finalizes the report.

The footer of each report links every earlier report, newest first. The build finds each year folder before the report year, and the reports in `OLDER_REPORTS` in `scripts/build_report.py` (2013, which has no folder here). A new year needs no edit. The links come from the Reports list on https://www.djangoproject.com/foundation/records/. When a report goes live, add it to that list too.

`theme: "2026"` in the front matter adds `class="theme-2026"` to `<html>`. The `.theme-2026` CSS block before `</head>` in `template/template.html` styles that report only: Django greens, one paper colour for content slides, full-green dividers that list the slides in their section, and a left-aligned cover. A report with no `theme` key keeps the original design, so 2025 does not change. For a new year, copy the block with a new class name, or reuse `theme: "2026"`.

Each built page starts with an HTML comment that links this repo and the year's `report.md`, and warns that the next push replaces admin edits. Editors see it in the admin text box; readers don't see it on the page. Before a push, compare the live page with the last pushed build, and copy any admin edits into `report.md` first.

`just push 2026 path/to/cookies.txt` (or `python3 scripts/push_flatpage.py 2026 --cookies path/to/cookies.txt`) replaces the page's content and leaves every other field alone, so a login-only page stays login-only. It then re-reads the admin page and checks the content matches. The cookie jar comes from a logged-in admin session. Keep it out of the repo (`cookies*.txt` is gitignored).

## Minutes and working groups

The minutes and charters are not in this repo. `just setup` clones [django/dsf-minutes](https://github.com/django/dsf-minutes), [django/steering-council](https://github.com/django/steering-council) and [django/dsf-working-groups](https://github.com/django/dsf-working-groups) into `upstream/` (gitignored), or pulls them if they exist. Run it again to get new changes.

- Board minutes: `upstream/dsf-minutes/<year>/`
- Steering Council minutes: `upstream/steering-council/meetings/<year>/` (they start in 2025)
- Working group and team charters: `upstream/dsf-working-groups/` (`active/`, `archive/`, `draft/`); `git log` there shows when each changed

The links in `<year>/notes.md` go to the minutes on GitHub.

## Planning docs

- [DSF 2025 Annual Impact Report - planning](https://docs.google.com/document/d/1RgPTezRXBRRBnWlVvE4qQmiy4h_14cj3Pw7hSJLpsIA/edit?usp=drive_link) (DSF account): goals, format, where it's published, and a [Draft tab](https://docs.google.com/document/d/1RgPTezRXBRRBnWlVvE4qQmiy4h_14cj3Pw7hSJLpsIA/edit?tab=t.yx31qu39o5r) with the outline, 2025 photo sources, finances and Platinum member blurbs.
- Ryan's 2025 draft in Drive: [impact-report-2025.md](https://docs.google.com/document/d/1pxQ8-uadRCH73-H6ZQ_wj2AT5FK3Ykcw/edit?usp=drive_link) and [impact-report-2025.pdf](https://drive.google.com/file/d/1W8mpgtEAfCxTT-2UOvQ-RltXC-CGAAuN/view?usp=drive_link) (2026-10-22). `2025/draft/` holds copies pulled 2026-12-09; Drive is the source.
- 2024: the [published report](https://www.djangoproject.com/foundation/reports/2024/) and its [planning doc](https://docs.google.com/document/d/1AAjnMx2QsF6mIjK0mJ8zqK5DP7_4oenYlf1nOolg0bA/edit?usp=drive_link).

## Slides

Every slide is a `:::` block. Fences nest by adding a colon, so a block inside a `:::` block opens with `::::`, the next level with `:::::`, and so on. Each block closes with the same number of colons it opened with.

```
::: slide #grants .slide--2col     one slide; #id and extra classes
::: divider #financial-overview    full-screen title card (## heading)
::: contents                       the Contents slide, built from the headings
::: member #member-rob-hudson area="Code" photo="https://…" alt="Rob"
                                   one Member showcase slide (### name, then the story);
                                   use initials="CG" when there is no photo
:::: div green                     a column; `green` is the sticker panel, `white` is white
:::: div .grid .md:grid-cols-2     any div with classes
:::: metrics                       number boxes, one per line: - **30** releases
:::: profiles                      photo cards: - ![Jeff](photo-url) Jeff Triplett / **President**
                                   use (PP) in place of the photo for initials
:::: html                          raw HTML, passed through untouched
```

The first heading in a slide gets the `#` anchor link and the `<id>-heading` id. The Contents slide lists every slide and divider except the member slides.

## Inside a slide

Standard Markdown: headings, lists, links, `**bold**`, `*italic*`, `> quotes`, `---`. HTML works inline as usual, and `<!-- TODO -->` comments carry through to the page. For a TODO that readers of the draft must see, put `{.todo}` on the line before a paragraph: it shows as a dashed yellow box. Remove every `.todo` box before the page goes public.

Put `{.class}` or `{#id .class}` on its own line just before a block to give it attributes, and right after a link for a button: `[Donate now](https://…){.button}`.

The highlights slide needs its `### Q1`… headings to keep the ids `highlights-q1`… (`{#highlights-q1}`), because present mode splits the slide into one slide per quarter by those ids.

## Presenting

Every page has a control bar in the bottom-right corner. **▶ Present** starts from the slide you're reading, and **Resume at N** picks up where you last stopped. While presenting, the URL tracks the slide (`#present/grants`), so a reload or a shared link opens on that slide. Links inside the deck, like the Contents slide, keep you in present mode.

A slide that is too tall for one screen can be split in present mode. Put `<hr class="present-break">` on its own line, with blank lines around it, between two blocks of the slide (in a two-column slide, inside the first column). Present mode shows each part as its own slide, and later parts repeat the heading with "(continued)". The page view and print ignore the marker. A highlights quarter with 11 or more items shows in two columns instead.

| Key | Does |
| --- | --- |
| P | start presenting from this slide, or stop |
| F | full screen (and start presenting) |
| K, ⌘K/Ctrl+K, ? or / | command palette: every command and slide, type to filter |
| G | the palette, slides only |
| a number, then Enter | go to that slide |
| → ← PageDown PageUp | next or previous slide |
| ↓ ↑ Space | scroll a tall slide, then move on |
| Home / End | first or last slide |
| B | blank the screen (any key brings it back) |
| T | switch light and dark theme |
| R | resume where you stopped |
| Esc | close the palette, unblank, leave full screen, then stop presenting |

Slide numbers are the present-mode numbers everywhere, with the highlights split into one slide per quarter.

## 2024

The 2024 report is published and is never rebuilt. `2024/published.html` is the page as served. `2024/published.md` is the same content converted to this format, for reading and comparing with 2025 and 2026 only. The build script refuses to build 2024, and `just report` skips it because there's no `2024/report.md`.
