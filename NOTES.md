# Notes
- Broke: min_years took the last number ("0-2 yrs" -> 2), so freshers were dropped; city aliases and dedupe were case-sensitive.
- Changed: min_years takes the lowest number; alias lookup lowercases the key; dedupe key is lowercased company/title/normalized city.
- Added: search() in jobfeed/feed.py (deduped, newest first) and Flask GET /jobs?city=&q= in api/index.py, plus requirements.txt.
- Dedupe key ignores URL entirely, so utm_* params cannot create duplicates.
- Threw away: nothing of substance.
- Not done: frontend page, deployment, and GitHub push. The agent did none of these; only a local git commit exists.
