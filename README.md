# Malaysia Auto Dashboard
1. Create a GitHub repo, upload everything in this folder.
2. Settings > Pages > Source: "Deploy from a branch", branch `main`, folder `/docs`.
3. Actions tab > "Update data" > Run workflow (first full refresh, 2007 to latest).
4. Share `https://<user>.github.io/<repo>/`. Data refreshes itself on the 11th of each month.
Note: data.gov.my publishes monthly (about the 10th). Public repos mean public data and dashboard; use a private repo with GitHub Enterprise Pages if access must be restricted.
Local preview: `cd docs && python -m http.server` (opening the file directly will not load data.json).
