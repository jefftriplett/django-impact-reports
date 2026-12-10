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

# Clone the minutes source repos into upstream/ (or pull them if they exist)
setup:
    #!/usr/bin/env bash
    set -euo pipefail
    mkdir -p upstream
    for repo in dsf-minutes steering-council; do
        if [ -d "upstream/$repo/.git" ]; then
            echo "pull $repo"
            git -C "upstream/$repo" pull --ff-only
        else
            echo "clone $repo"
            git clone "https://github.com/django/$repo.git" "upstream/$repo"
        fi
    done

# Refresh the minutes copies for a year from upstream/. Example: just minutes 2026
minutes year: setup
    #!/usr/bin/env bash
    set -euo pipefail
    y="{{year}}"
    if [ -d "upstream/dsf-minutes/$y" ]; then
        mkdir -p "minutes/board/$y"
        rsync -a --exclude template.md "upstream/dsf-minutes/$y/" "minutes/board/$y/"
    fi
    if [ -d "upstream/steering-council/meetings/$y" ]; then
        mkdir -p "minutes/steering-council/$y"
        rsync -a "upstream/steering-council/meetings/$y/" "minutes/steering-council/$y/"
    fi
