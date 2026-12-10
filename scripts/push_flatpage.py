#!/usr/bin/env python3
"""Push a built report page to its djangoproject.com flatpage, then check it landed.

    python3 scripts/push_flatpage.py 2026 --cookies ~/.config/djangoproject/cookies.txt

Replaces only the flatpage's content. Every other admin form field (title, URL,
template, "registration required", sites) is submitted exactly as it is, so a
login-only page stays login-only. Afterwards it re-reads the admin page and
checks the content matches the local file.

COOKIES is a Mozilla-format cookie jar from a logged-in djangoproject.com admin
session (for example from `curl -c`). Never commit it.
"""

import argparse
import html
import html.parser
import http.cookiejar
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://www.djangoproject.com"
ROOT = Path(__file__).resolve().parent.parent
FLATPAGES = {"2025": 288, "2026": 289}  # /foundation/reports/<year>/


class FormFields(html.parser.HTMLParser):
    """Collect the values the flatpage change form would submit."""

    def __init__(self):
        super().__init__()
        self.fields = []
        self.in_form = False
        self.select = None
        self.textarea = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "form" and a.get("id") == "flatpage_form":
            self.in_form = True
        if not self.in_form:
            return
        if tag == "input" and a.get("name"):
            kind = a.get("type", "text")
            if kind in ("checkbox", "radio"):
                if "checked" in a:
                    self.fields.append((a["name"], a.get("value", "on")))
            elif kind not in ("submit", "button", "image", "file"):
                self.fields.append((a["name"], a.get("value", "")))
        elif tag == "select":
            self.select = a.get("name")
        elif tag == "option" and self.select and "selected" in a:
            self.fields.append((self.select, a.get("value", "")))
        elif tag == "textarea":
            self.textarea = a.get("name")

    def handle_endtag(self, tag):
        if tag == "form":
            self.in_form = False
        elif tag == "select":
            self.select = None
        elif tag == "textarea" and self.textarea:
            self.fields.append((self.textarea, None))
            self.textarea = None


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("year", choices=sorted(FLATPAGES))
    parser.add_argument("--cookies", required=True, help="cookie jar from a logged-in admin session")
    args = parser.parse_args()

    page = ROOT / args.year / f"{args.year}-annual-impact-report.html"
    content = page.read_text(encoding="utf-8")
    jar = http.cookiejar.MozillaCookieJar(args.cookies)
    jar.load(ignore_discard=True, ignore_expires=True)
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    opener.addheaders = [("User-Agent", "Mozilla/5.0")]
    url = f"{BASE}/admin/flatpages/flatpage/{FLATPAGES[args.year]}/change/"

    form = FormFields()
    form.feed(opener.open(url).read().decode("utf-8"))
    if not form.fields:
        sys.exit("No flatpage form found. Is the cookie jar still logged in?")
    fields = [(name, content if name == "content" else value) for name, value in form.fields]
    data = urllib.parse.urlencode(fields + [("_continue", "Save and continue editing")]).encode()
    body = opener.open(urllib.request.Request(url, data=data, headers={"Referer": url})).read().decode("utf-8")
    if "was changed successfully" not in body or "errornote" in body or "errorlist" in body:
        sys.exit("The admin didn't accept the change.")

    time.sleep(2)
    check = opener.open(url).read().decode("utf-8")
    live = re.search(r'<textarea[^>]*name="content"[^>]*>(.*?)</textarea>', check, re.S)
    live = html.unescape(live.group(1)).replace("\r\n", "\n").lstrip("\n").rstrip() if live else ""
    matches = live == content.replace("\r\n", "\n").rstrip()
    login_only = bool(re.search(r'<input[^>]*name="registration_required"[^>]*checked', check))
    print(f"{args.year}: saved to flatpage {FLATPAGES[args.year]} | matches local: {matches} | login-only: {login_only}")
    if not matches:
        sys.exit(1)


if __name__ == "__main__":
    main()
