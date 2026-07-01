# Learning Log

## Day 1

### Topics Learned

- Git initialization
- Project structure
- Virtual environments
- requests library
- How browsers request HTML

### Problems Faced

- Antigravity IDE couldn't detect BeautifulSoup.
- Fixed by selecting particular Interpreter
- using Developer: Reload Window.

### Lessons

Sometimes the environment is the issue, not the code.

## Day 2

### Learned

- HTTP Status Codes
- requests.get()
- HTML
- Difference between scraping and parsing

### Achievement

Successfully downloaded the Masters London webpage and saved it locally.

---

## Session 2
**Date:** 30 June 2026

### Goal
Extract all match metadata from the Valorant Masters London 2026 tournament page.

---

## What I Learned

### 1. Web Scraping Workflow

A scraper follows four main steps:

Website
→ HTTP Request
→ HTML Parsing
→ Structured Data

Libraries used:
- requests
- BeautifulSoup
- pandas

---

### 2. Difference between Pages

Initially I scraped:

https://www.vlr.gg/event/2765/...

which is the Overview page.

The correct endpoint for match extraction was:

https://www.vlr.gg/event/matches/2765/.../?series_id=all

Lesson:
Always verify that the URL contains the data you actually need before writing selectors.

---

### 3. HTML Inspection

Used Chrome DevTools to inspect page structure.

Important observations:

- `wf-card` → container for a day's matches
- `match-item` → individual match card
- `match-item-time` → match time
- `match-item-event` → stage + round
- `match-item-vs-team-score` → team scores

---

### 4. BeautifulSoup Concepts

Learned:

- `find()`
- `find_all()`
- `.text`
- `.strip()`
- `.get()`
- Nested HTML
- Why `.text` returns text recursively

---

### 5. Parsing

Created:

```python
parse_match(match)
```

The function extracts:

- Team 1
- Team 2
- Score
- Time
- Round
- Stage
- URL

and returns one dictionary representing one match.

---

### 6. Data Thinking

Instead of thinking:

"I am scraping HTML."

Think:

"One HTML card = One record."

That record later becomes:

Dictionary
↓

DataFrame
↓

CSV
↓

SQL Table
↓

Power BI

---

## Problems Faced

### Problem 1

BeautifulSoup couldn't import.

Solution:
Reloaded Antigravity IDE window.

---

### Problem 2

No match links were found.

Cause:
Using the Overview page instead of the Matches page.

Solution:
Changed the URL to the matches endpoint.

---

### Problem 3

Stage contained both Round and Stage.

Cause:
The parent HTML element contained nested child elements.

Solution:
Inspected the HTML tree and extracted only the required text.

---

## Deliverables Completed

✅ Created `tournament_scraper.py`

✅ Extracted all 24 tournament matches

✅ Built `parse_match()`

✅ Generated `matches.csv`

✅ Uploaded project to GitHub

---

## Biggest Lesson Today

Debugging isn't guessing.

The process is:

Observe
↓

Inspect
↓

Understand
↓

Then write code.

---

## Next Sprint

- Design database schema
- Build match scraper
- Extract player statistics
- Generate player_stats.csv

## Questions for Tomorrow

- How should the SQL database be designed?
- How do matches relate to maps?
- What should be the primary keys?
- How do we scrape player statistics efficiently?