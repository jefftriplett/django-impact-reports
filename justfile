# List recipes
default:
    @just --list

# Build an impact report page from source/<year>.md (no year: build all)
report *years:
    #!/usr/bin/env bash
    set -euo pipefail
    years="{{years}}"
    [ -n "$years" ] || years=$(ls source/ | sed -n 's/^\([0-9]\{4\}\)\.md$/\1/p')
    for y in $years; do uv run scripts/build_report.py "$y"; done

# Count Django releases by year from PyPI. Example: just releases 2025 2026
releases *years:
    python3 scripts/pypi_releases_by_year.py {{years}}
