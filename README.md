# K-Travel Kit (ktravelkit.com)

Practical Korea travel guide for foreign visitors.

- `public/` — the live website (static HTML/CSS). Cloudflare deploys this folder.
- `src/` — the page generator (`build.py` + `pages/content_en.py`). Edit content there, then run
  `python3 src/build.py public` to rebuild `public/`.
- `wrangler.jsonc` — Cloudflare Workers config. `name` must match the Worker in the dashboard.

Deploys automatically when changes are pushed to `main` (Cloudflare Workers Builds).

## Deploy
Pushing to `main` auto-deploys to ktravelkit.com via Cloudflare Workers Builds.
