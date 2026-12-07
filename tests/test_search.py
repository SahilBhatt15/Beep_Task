from jobfeed.feed import search

JOBS = [
    {"id": "A1", "title": "Data Analyst", "company": "Acme", "city": "bangalore", "experience": "0-2 yrs", "posted_on": "2026-11-10"},
    {"id": "A2", "title": "DATA ANALYST", "company": "acme", "city": "Bengaluru", "experience": "Fresher", "posted_on": "2026-11-12"},
    {"id": "A3", "title": "Business Analyst", "company": "Beta", "city": "Bengaluru", "experience": "Fresher", "posted_on": "2026-11-20"},
    {"id": "A4", "title": "Backend Developer", "company": "Gamma", "city": "Bengaluru", "experience": "Internship", "posted_on": "2026-11-20"},
    {"id": "A0", "title": "Product Analyst", "company": "Delta", "city": "Bengaluru", "experience": "0-1 years", "posted_on": "2026-11-20"},
    {"id": "A5", "title": "Data Analyst", "company": "Epsilon", "city": "Pune", "experience": "Fresher", "posted_on": "2026-11-25"},
    {"id": "A6", "title": "Senior Analyst", "company": "Zeta", "city": "Bangalore", "experience": "5+ years", "posted_on": "2026-11-28"},
]

def test_city_alias_and_query_filter():
    res = search(JOBS, city="bangalore", role_contains="analyst")
    assert {j["id"] for j in res} == {"A1", "A3", "A0"}
    assert all(j["city"] == "Bengaluru" for j in res)

def test_sorted_newest_first_then_id():
    res = search(JOBS)
    assert [j["id"] for j in res] == ["A5", "A0", "A3", "A4", "A1"]

def test_no_duplicates_in_results():
    res = search(JOBS, fresher_only=False)
    keys = [(j["company"].lower(), j["title"].lower(), j["city"]) for j in res]
    assert len(keys) == len(set(keys))

def test_fresher_only_false_returns_more():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))
    assert "A6" in {j["id"] for j in search(JOBS, fresher_only=False)}
