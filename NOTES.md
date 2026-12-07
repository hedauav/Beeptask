# Notes
- Broke: `min_years` took the highest number ("0-2 yrs" gave 2), so freshers were dropped. City alias lookup was case-sensitive, and the dedupe key ignored case and city aliases.
- Changed: `min_years` takes the lowest number, alias lookup lowercases the key, and the dedupe key is lowercased company + title + normalized city.
- Added `search(jobs, city, role_contains, fresher_only)` in `jobfeed/feed.py` (deduped, newest first) and Flask `GET /jobs?city=&q=` in `api/index.py`.
- Live: https://job-feed-starter-kappa.vercel.app/jobs?city=Pune&q=analyst
- Threw away: URL-based dedupe, since the docstring and ISSUE.md define a duplicate as same company + title + city.
- Also skipped: frontend, database, any framework extras. `pytest.ini` is tiny and only lets plain `pytest -q` import the package.
- Limits: backend track only. No new tests were added.
- GitHub to Vercel auto-deploy is not connected. It was deployed with the Vercel CLI.
