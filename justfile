# List recipes
default:
    @just --list

# Build an impact report page from <year>/report.md (no year: build every year that has one)
report *years:
    #!/usr/bin/env bash
    set -euo pipefail
    years="{{years}}"
    [ -n "$years" ] || years=$(ls -d [0-9][0-9][0-9][0-9]/report.md 2>/dev/null | cut -c1-4)
    for y in $years; do uv run scripts/build_report.py "$y"; done

# Count Django releases by year from PyPI. Example: just releases 2025 2026
releases *years:
    python3 scripts/pypi_releases_by_year.py {{years}}

# Push a built page to its djangoproject.com flatpage and verify it. Example: just push 2026 ~/cookies.txt
push year cookies:
    python3 scripts/push_flatpage.py {{year}} --cookies {{cookies}}

# Clone the board and Steering Council minutes and the working groups repos into upstream/ (or pull them if they exist)
setup:
    #!/usr/bin/env bash
    set -euo pipefail
    mkdir -p upstream
    for repo in dsf-minutes steering-council dsf-working-groups; do
        if [ -d "upstream/$repo/.git" ]; then
            echo "pull $repo"
            git -C "upstream/$repo" pull --ff-only
        else
            echo "clone $repo"
            git clone "https://github.com/django/$repo.git" "upstream/$repo"
        fi
    done
