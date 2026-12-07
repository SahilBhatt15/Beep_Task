# Prompts used

I used an AI coding assistant for this task. These are the prompts I gave it, in order.

## 1. Main task prompt

```
This is a hiring-task repo (Python job feed). Read ISSUE.md, README.md, jobfeed/feed.py, the tests folder and data/jobs.json first. I'm doing the BACKEND track.

Do the following, in order:

1. Fix the bugs in jobfeed/feed.py so ALL existing tests pass. Do NOT edit any existing test file. Keep all existing function names and signatures exactly (hidden tests use them):
   - normalize_city: alias lookup must be case-insensitive ("Bangalore", "bangalore" -> "Bengaluru"; "PUNE" -> "Pune").
   - min_years: return the LOWEST number in the string ("0-2 yrs" -> 0, "1-3 years" -> 1, "5+ years" -> 5), not the last.
   - dedupe: key must ignore case: (company lower, title lower, normalize_city(city)). Keep first occurrence.
   - fresher_feed: filter fresher posts first, then dedupe, then normalize city.
   - load(): open with encoding="utf-8".

2. Add search(jobs, city=None, role_contains=None, fresher_only=True) to jobfeed/feed.py:
   - fresher_only=True uses fresher_feed(jobs); otherwise dedupe all jobs and normalize city.
   - city filter compares normalize_city(city) to the normalized job city (so "bangalore" matches "Bengaluru").
   - role_contains is a case-insensitive substring match on title.
   - return a list sorted newest first by posted_on, tie-break by id ascending.

3. Create app.py at repo root using Flask:
   - GET /jobs?city=Pune&q=analyst&fresher_only=true -> JSON {"count": n, "jobs": [...]}, calling search().
   - GET / -> small health JSON.
   - load data/jobs.json using a path relative to app.py, not the current directory.
   - runnable with `python app.py` and with `gunicorn app:app`.

4. Create requirements.txt with flask, gunicorn, pytest.

5. Add a NEW test file tests/test_search.py (don't touch the existing test file) covering: city alias + query filter, newest-first sort, no duplicates in results, and fresher_only=False returns more results.

6. If pytest can't import jobfeed, add an empty conftest.py at the repo root (don't move or edit tests).

7. Run `python -m pytest -q` and fix until everything passes. Then start the app and hit /jobs?city=Pune&q=analyst once to confirm it returns JSON.

8. Write NOTES.md, MAX 10 lines, plain and honest: what broke (the 3 bugs), what I changed, what I threw away (e.g. URL-based dedupe with stripped utm params), and data oddities noticed but NOT changed (Navi Mumbai aliased to Mumbai; "Senior Software Engineer" marked Fresher; "Intern" titles asking 5+ years). Leave a line "Could not do: " for me to fill in.

9. Add a short "How to run" section to README.md (install, pytest, run server, example URL).

Keep changes minimal and readable. Don't add frameworks or files beyond these. At the end, show me a summary of every file changed, the pytest output, and the fresher feed count before vs after the fix.
```

## 2. Follow-ups

- When Python wasn't installed: chose to install Python 3.12 via winget and use a local venv.
- "if all things done what to do for the submissions?"
- Pasted the submission requirements and asked what to put for each item.
- "add gitignore, PROMPTS.md and commit it"

## What I checked myself

- All 7 tests pass (`python -m pytest -q`).
- `GET /jobs?city=Pune&q=analyst` returns JSON. The 1 result is correct, since the other Pune analyst posts need 2+ years.
- Fresher feed count: 132 before the fix, 176 after.
