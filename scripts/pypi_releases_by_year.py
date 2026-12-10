#!/usr/bin/env python3
"""Count a PyPI package's releases by year, from PyPI's JSON API.

Used for the DSF Annual Impact Report's "by the numbers" release stats.

A release's date is its earliest file upload. Each version is one of:
  feature  X.Y        (6.0, 6.1)
  patch    X.Y.Z      (5.2.9, 6.0.1)
  pre      alpha, beta, release candidate (6.1a1, 6.1b1, 6.1rc1)

Examples:
  python3 scripts/pypi_releases_by_year.py 2025 2026
  python3 scripts/pypi_releases_by_year.py --list 2026
  python3 scripts/pypi_releases_by_year.py --json 2025 2026
  python3 scripts/pypi_releases_by_year.py --package wagtail 2026
  python3 scripts/pypi_releases_by_year.py --file django.json 2025
"""
import argparse
import json
import re
import sys
import urllib.request
from collections import defaultdict

KINDS = ("feature", "patch", "pre")


def load(package, path=None):
    if path:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    url = f"https://pypi.org/pypi/{package}/json"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def kind(version):
    if re.search(r"(a|b|rc)\d+$", version):
        return "pre"
    if re.fullmatch(r"\d+\.\d+", version):
        return "feature"
    if re.fullmatch(r"\d+\.\d+\.\d+", version):
        return "patch"
    return "other"


def releases_by_year(data, years=None):
    """Return {year: {kind: [(date, version), ...]}}, oldest first."""
    out = defaultdict(lambda: defaultdict(list))
    for version, files in data["releases"].items():
        # Skip versions with no files (nothing was uploaded) or all files yanked.
        files = [f for f in files if not f.get("yanked")]
        if not files:
            continue
        date = min(f["upload_time"] for f in files)[:10]
        year = date[:4]
        if years and year not in years:
            continue
        out[year][kind(version)].append((date, version))
    for kinds in out.values():
        for rows in kinds.values():
            rows.sort()
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("years", nargs="*", help="years to count (default: all)")
    p.add_argument("--package", default="Django")
    p.add_argument("--file", help="read a saved PyPI JSON file instead of fetching")
    p.add_argument("--list", action="store_true", help="also list every version and its date")
    p.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = p.parse_args()

    by_year = releases_by_year(load(args.package, args.file), set(args.years) or None)
    if not by_year:
        sys.exit(f"No {args.package} releases found for {' '.join(args.years) or 'any year'}.")

    if args.json:
        print(json.dumps({
            year: {
                "total": sum(len(by_year[year][k]) for k in ("feature", "patch")),
                **{k: [{"version": v, "date": d} for d, v in by_year[year][k]] for k in by_year[year]},
            }
            for year in sorted(by_year)
        }, indent=2))
        return

    print(f"{args.package} releases by year (from PyPI upload dates)\n")
    print(f"{'Year':<6}{'Feature':>9}{'Patch':>7}{'Total':>7}{'Pre':>6}")
    for year in sorted(by_year):
        k = by_year[year]
        feature, patch, pre = len(k["feature"]), len(k["patch"]), len(k["pre"])
        print(f"{year:<6}{feature:>9}{patch:>7}{feature + patch:>7}{pre:>6}")
    print("\nTotal = feature + patch. Pre = alphas, betas, and release candidates.")

    if args.list:
        for year in sorted(by_year):
            print(f"\n{year}")
            for name in KINDS + ("other",):
                rows = by_year[year].get(name)
                if rows:
                    print(f"  {name}: " + ", ".join(f"{v} ({d})" for d, v in rows))


if __name__ == "__main__":
    main()
