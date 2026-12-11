---
description: Clone or pull the minutes and working groups repos into upstream/
allowed-tools: Bash(just setup), Bash(git -C upstream/*), Bash(git clone https://github.com/django/*), Bash(ls upstream/*), Bash(mkdir -p upstream)
---

Get the reference repos for this project up to date.

1. Run `just setup` from the root of the repo. It clones `django/dsf-minutes`, `django/steering-council` and `django/dsf-working-groups` into `upstream/`, or pulls them with `--ff-only` if they exist.
2. If `just` is not installed, do the same by hand for each repo: `git clone https://github.com/django/<repo>.git upstream/<repo>` when `upstream/<repo>` does not exist, or `git -C upstream/<repo> pull --ff-only` when it does.
3. If a pull fails, show the error and stop. Do not reset, stash or delete anything in `upstream/`.
4. Report, for each repo: cloned, updated or already current, the newest minutes file in `upstream/dsf-minutes/<latest year>/` and `upstream/steering-council/meetings/<latest year>/`, and the newest commit in `upstream/dsf-working-groups/`.

`upstream/` is gitignored and read-only reference material. Do not copy the minutes or charters into this repo; `<year>/notes.md` cites them by GitHub URL.
