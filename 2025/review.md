# 2025 Impact Report: quick review

Reviewed 2026-11-30. The draft is [impact-report-2025.md](https://docs.google.com/document/d/1pxQ8-uadRCH73-H6ZQ_wj2AT5FK3Ykcw/edit?usp=drive_link), in the "2025 annual impact report" Drive folder. Ryan started it on 2026-11-16 and Jeff last edited it on 2026-11-30. Ryan also left [impact-report-2025.pdf](https://drive.google.com/file/d/1W8mpgtEAfCxTT-2UOvQ-RltXC-CGAAuN/view?usp=drive_link), dated 2026-10-22. I compared the draft with the published [2024 Annual Impact Report](https://www.djangoproject.com/foundation/reports/2024/).

## Fix before it goes out

- [ ] The Plans section is copied from the 2024 report. "2025 Board statement", the 6.x Steering Council statement and the $750K/$1M "Imagine what we could achieve" lists all match the 2024 text word for word. The report comes out in 2026, so it needs plans for 2026 and beyond, written by the 2026 board (Jeff as President, Afi as Vice President) and the current Steering Council.
- [ ] The Executive Director is described as still being hired. The Leadership message and the fundraising call to action both say "we are hiring". If the report comes out after the announcement, say the role is filled. Until then, keep the name out.
- [ ] Stale calls to action. "Thank You" asks for help with the "2025 fundraising goal" and "DjangoCon Africa / US 2025". The fundraising section says the 2026 goal "has been raised to $500,000"; by publication that becomes a result to report, since we're at about $500K for 2026.
- [ ] The Leadership message has no signatory. It was drafted "in the style of Jeff Triplett" and still has the AI tells: em dashes, "Twenty years.", "quietly, every single day", and "The goal was never to keep Django the same. It was to…". Decide who signs it (2025 president Thibaud, or Jeff as 2026 president), then rewrite it in that person's voice.
- [ ] Internal links and details. The financial source links the Treasurer Highlights Google Sheet, which readers likely can't open (or shouldn't). "Proposal #2", "paralegal hiring under way" and "Catherine’s hours increased" are internal tracker wording.

## Check the facts

- [ ] Net income: −$17,946 in the text, but income minus expenses is −$17,947, and so is the balance change ($274,498 − $256,551). Expenses also add up to $357,094, not $357,095. These are probably rounding errors, but match them to the Treasurer sheet.
- [ ] "Planned drawdown": confirm the board planned the deficit before calling it that.
- [ ] Credit for features in Fellows Highlights. The draft credits Fellows with composite primary keys (Sarah) and CSP (Natalia). Community contributors wrote most of that code, and the Fellows reviewed and merged it. Reword so contributors aren't erased.
- [ ] Q3 "2026 DSF Board elections run": board elections usually run in Q4. Check the timing.
- [ ] Q2 "Third Django Fellow hired" and Q3 "Welcomed new Fellow Jacob Tyler Walls" say the same thing twice. Keep one.
- [ ] Corporate members: the TODO to check against Dec 2025 records is still open. Healthchecks.io sits out of order at the end of Silver.
- [ ] The Tim Schilling quote (Felipe Villegas) and the Member of the Month quotes need sign-off from the people quoted (TODO in the draft).
- [ ] Acknowledgements: Andrew Godwin, Benjamin Balder Bach and Raffaella Suardini are marked tentative, and the contributors list ends with "Others (To Be Added)".
- [ ] "PyCons on nearly every continent" overstates it: the only North American grant was DjangoCon US, and there was nothing in South America or Oceania.

## Gaps compared with 2024

- [ ] No narrative highlights. In 2024 each highlight got a short section with photos (Djangonaut Space, Django Girls at 10, DjangoCon Europe and US, GSoC, CHAOSS badge). The 2025 draft only lists bullets by quarter. The 20th birthday, Django 6.0, becoming a CNA and DjangoCon Africa would each be worth a few paragraphs.
- [ ] No Developers Survey section. 2024 had "Insights from the Django Developers Survey"; the 2025 survey (about 4,600 responses) would fit here.
- [ ] No corporate members section with logos. 2024 had "Our 2024 Corporate Members". 2025 only has a text list under finances.
- [ ] Every image is a placeholder: cover, Sankey, grants map, board and Steering Council photos (the last two reuse the 2024 photos).

## Fine as is

- The grants table adds up: 22 grants, $27,135, and the regional totals and percentages are right. The euro conversions use believable ECB month-end rates.
- Income lines add up to $339,148, and the $300K goal claim agrees with it.
- The structure follows the 2024 report, so the design work can reuse the template.

## Useful from last year's planning doc

[DSF 2025 Annual Impact Report - planning](https://docs.google.com/document/d/1RgPTezRXBRRBnWlVvE4qQmiy4h_14cj3Pw7hSJLpsIA/edit?tab=t.yx31qu39o5r) has two tabs: Planning and [Draft](https://docs.google.com/document/d/1RgPTezRXBRRBnWlVvE4qQmiy4h_14cj3Pw7hSJLpsIA/edit?tab=t.yx31qu39o5r). It's a 2024 working copy partly updated for 2025: the highlights, member stories and leadership message are still 2024 text, but the finances, the fundraising section and the photo list are 2025.

Worth carrying over:

- The Planning tab's reasons for doing a report at all: transparency, community building and fundraising, plus reuse as a sponsorship deck. We also advertise the impact report as a perk for Corporate Members, so we owe them one.
- The publication plan: HTML for accessibility, linked from the Records page, announced in a blog post, emailed to Individual and Corporate Members, and shared on the forum, Discord and social media.
- The Draft tab's outline table has a Status column. Use it as the tracker for the MVP.
- The Photos table already lists 2025 sources: the DjangoCon US 2025 Flickr album, DjangoCon Europe 2025 (credit through the organizers, Bia), EuroPython 2025, and question marks for Django Day Copenhagen and Django India. Board and Fellow headshots are ticked off; 2026 board photos are still pending.
- One logo and one quote per Platinum member, with draft blurbs for Sentry, JetBrains, Kraken, DEFNA and Platform.sh. The 2025 Platinum list is Sentry, JetBrains, Kraken Tech and PostHog, so check it first.
- A finance TODO worth keeping: tie donations to what they paid for (Fellows, Django Girls, sprints).
- Its acknowledgements list has names the Markdown draft lacks: Priya Pahwa, Eli Rosselli, Emmanuel Katchy and Stephanie Goulet.

The two drafts disagree on the numbers:

- [ ] Individual donations: $124,979 in the Draft tab, $124,978 in the Markdown.
- [ ] Expenses: the Draft tab lists $35,428 in "professional fees including hosting". The Markdown has $15,938 for bank fees, office, hosting and SaaS combined. With $35,428, expenses come to $376,584, which doesn't match the −$17,946 net. Check both against the Treasurer sheet.

## MVP for 2025

The goal is a small report that ships, not the 15–25 page custom design from the plan. The Markdown draft already has most of it. To get there:

1. Keep: About, the quarterly highlights as bullets, Fellows highlights, the financial overview, the grants list, the corporate members list, and the "how to support" list.
2. Rewrite short: the leadership message, signed by whoever the board picks, and a few lines on 2026 plans from the current board in place of the copied 2024 statements. Cut the Steering Council statement unless the Council sends a new one.
3. Optional: the three member stories, if the people quoted approve them in time. Otherwise drop the section.
4. Images: the cover, the Sankey chart and one board photo. Leave the grants map and per-highlight photos for next year.
5. Reuse the 2024 report's HTML page on djangoproject.com, not a new design.
6. Before publishing: work through "Fix before it goes out" and "Check the facts" above, and delete the TODOs and HTML comments.

## Formatting

- [ ] The in-kind donors paragraph is indented inside the Bronze bullet, so it will render as part of that list.
- [ ] Title wording varies: the H1 says "2025 Django Impact Report" and the cover TODO says "2025 Django Software Foundation Annual Impact Report".
- [ ] Remove the HTML comments with issue numbers (#16–#25) and the italic TODOs before publishing.
