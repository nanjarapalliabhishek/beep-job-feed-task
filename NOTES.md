# Notes
- Broke: min_years used the LAST number, so "0-2 yrs" -> 2 and "1-3 years" -> 3, hiding freshers.
- Broke: normalize_city looked up aliases case-sensitively ("bangalore" missed), so city names stayed inconsistent.
- Broke: dedupe compared raw company/title/city, so "DATA ANALYST"/"pune" counted as a different post.
- Changed: min_years now takes the lowest number; alias lookup uses c.lower(); dedupe key is lowercased and uses the normalized city.
- Added: search() in jobfeed/feed.py (city, title text, fresher_only; newest first) and Flask app.py serving GET /jobs?city=Pune&q=analyst.
- Tests were not edited. All 3 pass.
- Threw away: no frontend, no pagination, no fuzzy search. Dedupe ignores url on purpose (key is company+title+city as the docstring says).
- Not done: deployment (run locally only). Data is not validated beyond the fields in jobs.json.
