# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## How to run
```
pip install -r requirements.txt
python -m pytest -q
python app.py                 # dev server on http://localhost:5000
gunicorn app:app              # production (Linux/macOS; gunicorn doesn't run on Windows)
```
Example: http://localhost:5000/jobs?city=Pune&q=analyst&fresher_only=true returns `{"count": n, "jobs": [...]}`, newest first.
