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

## Booking confirmation voucher (PDF by email)
- Designed in /admin → 바우처 (content key `voucher`, live PDF preview). Per-product text: 상품·가격 → 바우처에 들어갈 안내 (`voucherMeet`, `voucherNote`).
- Sent automatically when a booking is paid (PayPal/Stripe) if "자동으로 보내기" is on; pay-later bookings: 예약 내역 → 확정 + 보내기. Admin can download the PDF or resend.
- PDF is drawn by src/worker/pdf.js (Helvetica, JPEG logo; logos are converted to JPEG in the admin). English/Latin text only.
- Sent with the `SENDER` send_email binding. Needs **Workers Paid** (customer addresses) and **ktravelkit.com onboarded to Email Sending**. Until then the send fails and the reason shows in 예약 내역.
- D1: `voucher_at`, `voucher_err` columns (applied).

## Online payment (PayPal Checkout, used first)
- Worker secrets: `PAYPAL_CLIENT_ID`, `PAYPAL_CLIENT_SECRET` (PayPal Developer → Apps & Credentials → your app, Live). Optional variable `PAYPAL_ENV = "sandbox"` for testing with sandbox keys.
- Card payments through PayPal are off (only the PayPal button shows). To turn the Debit/Credit Card button on, add the Worker variable `PAYPAL_CARD = on`.
- If both PayPal and Stripe keys exist, PayPal is used. Without any keys, bookings work as before (no payment).
- PayPal can't charge in won: the total is converted to USD at the daily rate (open.er-api.com, cached 6 h, rounded up to the cent) and shown to the customer before paying. The admin booking list shows the USD amount.
- Flow: /api/book holds the stock 30 min and creates the PayPal order → customer approves in the PayPal popup (PayPal account or card) → /api/paypal/capture captures, marks paid, emails the owner. Cancel releases the stock; a late approval re-takes the stock if still free, otherwise it is refused before any charge.
- D1: `ALTER TABLE bookings ADD COLUMN pay_amount TEXT;` (already applied).

## Online payment (Stripe Checkout, on hold)
- Worker secrets: `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`. Without them bookings work as before (no payment).
- Webhook endpoint: `https://ktravelkit.com/api/stripe/webhook` with events `checkout.session.completed`,
  `checkout.session.expired`, `checkout.session.async_payment_succeeded`, `checkout.session.async_payment_failed`.
- Flow: /api/book holds the stock and returns a Checkout URL (KRW, 30-minute hold) → paid webhook sets status `paid`
  and emails the owner → expired / cancelled releases the stock. Products can opt out (`payNow: false`) in /admin.

## Search engine pings (IndexNow)

- `https://ktravelkit.com/api/indexnow` sends every sitemap URL to IndexNow (api.indexnow.org, Naver, Yandex, Bing).
  Engines share submissions, so one `200`/`202` is enough (`"accepted": true`).
- Bing usually answers `429` to this call: the Worker runs on Cloudflare's shared IPs and other sites use up Bing's per-IP quota.
  It is not about this site. To send to Bing directly, open this in a normal browser (your own IP), one URL at a time:
  `https://www.bing.com/indexnow?url=<page URL>&key=cd183977b2674659b8e9ef535561d46f`
  or submit in Bing Webmaster Tools → URL Submission.
