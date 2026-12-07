# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
See `ISSUE.md` for the task and `NOTES.md` for what was changed.

## Run the tests

```
pip install pytest flask
pytest -q
```

## Run the API locally

```
flask --app api/index run
```

## Endpoint

`GET /jobs?city=&q=`

- `city` (optional): exact city after alias cleanup, case-insensitive (e.g. `bangalore` matches Bengaluru).
- `q` (optional): case-insensitive text to look for in the job title.

Returns a JSON list of fresher jobs, deduped, newest first.

Example: https://job-feed-starter-kappa.vercel.app/jobs?city=Pune&q=analyst
