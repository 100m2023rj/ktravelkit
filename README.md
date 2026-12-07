# K-Travel Kit (ktravelkit.com)

Practical Korea travel guide for foreign visitors.

- `public/` — the live website (static HTML/CSS). Cloudflare deploys this folder.
- `src/` — the page generator (`build.py` + `pages/content_en.py`). Edit content there, then run
  `python3 src/build.py public` to rebuild `public/`.
- `wrangler.jsonc` — Cloudflare Workers config. `name` must match the Worker in the dashboard.

Deploys automatically when changes are pushed to `main` (Cloudflare Workers Builds).

## Deploy
Pushing to `main` auto-deploys to ktravelkit.com via Cloudflare Workers Builds.

## Admin editor (/admin)
- `ktravelkit.com/admin`: products, option prices, add-ons, Canva detail images, availability (weekdays, start/end dates,
  days off, cutoff "same day / N days before at HH:MM"), daily stock + per-date stock calendar, last-minute deals, photos, bookings.
- Login: the Worker secret `ADMIN_PASSWORD` (Cloudflare dashboard → Workers → empty-frost-5792 → Settings → Variables and Secrets).
- Saved data lives in D1 (`content`, history in `content_history`), uploads in KV (`MEDIA`, served at `/media/<id>`).
  The Worker writes it into the static pages on the way out (src/worker/index.js `rewrite`), so nothing needs rebuilding.
  When nothing is saved, the defaults built from `src/pages/booking.py` / `content_en.py` (src/worker/products.json, deals.json) are used.
- Local test: `node --experimental-sqlite` harness (D1 → sqlite, KV → Map, ASSETS → ./public).

## Online payment (Stripe Checkout)
- Worker secrets: `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`. Without them bookings work as before (no payment).
- Webhook endpoint: `https://ktravelkit.com/api/stripe/webhook` with events `checkout.session.completed`,
  `checkout.session.expired`, `checkout.session.async_payment_succeeded`, `checkout.session.async_payment_failed`.
- Flow: /api/book holds the stock and returns a Checkout URL (KRW, 30-minute hold) → paid webhook sets status `paid`
  and emails the owner → expired / cancelled releases the stock. Products can opt out (`payNow: false`) in /admin.
