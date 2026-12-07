# Notes
Broke: `min_years` took the last number ("0-2 yrs" -> 2), so many fresher posts were dropped; city alias lookup was case-sensitive ("bangalore" stayed as-is); `dedupe` compared raw strings, so "DATA ANALYST"/"pune" duplicates survived.
Changed: lowest number wins; aliases looked up lowercased; dedupe key = (company lower, title lower, normalized city), first post kept; `fresher_feed` filters freshers before deduping; `load` reads UTF-8. Fresher feed went from 132 to 176 posts.
Added: `search()` (city alias + title substring, newest first, id tie-break), Flask `app.py` with `GET /jobs`, `tests/test_search.py`, empty `conftest.py` so plain `pytest` can import `jobfeed`.
Threw away: URL-based dedupe after stripping `utm_*` params. The company+title+city key already catches those duplicates, and the URL adds nothing to it.
Noticed, not changed (data oddities):
- "Navi Mumbai" is aliased to "Mumbai". It's a separate city, but I kept the existing alias.
- Some "Senior Software Engineer" posts are marked Fresher/Internship, so they appear in the fresher feed.
- Some "... Intern" titles ask for 5+ years, so they're excluded because filtering uses `experience`, not the title.
Could not do: test `gunicorn app:app` (it doesn't run on Windows, only `python app.py` was tested); no live deploy of the API.
