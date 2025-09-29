# API Endpoints (MVP)

## Authentication
- `POST /api/auth/login/` — login (session)
- `POST /api/auth/register/` — register user

## Master
- `GET /api/master/dashboard/` — get master trades + AI forecasts
- `POST /api/master/trade/{id}/approve/` — approve AI trade
- `POST /api/master/trade/{id}/close/` — manual close

## Copy Trader
- `GET /api/copy/dashboard/` — get mirrored trades
- `POST /api/copy/settings/` — update risk settings
- `POST /api/copy/pause/` — pause copying
- `POST /api/copy/resume/` — resume copying

## Payments
- `POST /api/payments/create-session/` — create Stripe Checkout session
- `POST /api/payments/webhook/` — Stripe webhook receiver

## Internal
- `POST /api/copy/broadcast/` — internal endpoint (enqueue broadcast task)
