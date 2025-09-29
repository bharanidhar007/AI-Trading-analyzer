# Trading Copy Platform - Starter Repo

This repository contains a scaffold for a copy-trading web application:
- Django backend (REST) with Celery tasks and a Stripe webhook scaffold.
- React frontend mock (TypeScript-ready) with Master and Copy dashboards.
- Documentation with API endpoints and DB schema.

## How to run (backend)
1. Create a Python virtualenv
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Run migrations and start Django
   ```bash
   cd backend
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
3. Run a Redis instance for Celery, then start Celery:
   ```bash
   celery -A backend.celery_app worker -l info
   ```

## How to run (frontend)
```bash
cd frontend
npm install
npm start
```

## What is included
- `backend/` — Django project with `trading` app (models, tasks, views).
- `frontend/` — React mock UI (components, app shell).
- `docs/` — API & DB docs (ENDPOINTS.md, DB_SCHEMA.md)

## Notes
- The Stripe webhook handler is a scaffold — in production you MUST verify `stripe.Signature` using the Stripe library and endpoint secret.
- Execution adapter is simulated; plug-in a real broker adapter (MetaApi, broker REST/MT4 bridge) for live trading.
- Treat this repo as a starting point to implement tests, CI, and security hardening.


## AI Forecasting (open-source) integration added

- New Django app: `ai_forecast/` with endpoint: `GET /api/forecast/?symbol=EURUSD&days=90`
- Uses (if installed): `talib`, `prophet`, `pandas`, `numpy`. If not installed, it falls back to simpler implementations.
- Frontend: `ForecastCard` component in React fetches and displays the Prophet forecast and TA indicators.

### To install additional dependencies (system may require):
- TA-Lib often requires system library `libta-lib` on Linux.
- Prophet may require a working C++ toolchain.

Install Python requirements:
```bash
pip install -r requirements.txt
```

Run Django migrations:
```bash
cd backend
python manage.py migrate
```

Start server and frontend as before.


## CSV Upload for real OHLCV data
You can upload a CSV at runtime to use as real historical data:
- Endpoint: `POST /api/upload_ohlcv/` (form field `file`, optional `symbol`)
- CSV must include columns: ds, open, high, low, close, volume
- Saved to `ai_forecast/data/<symbol>.csv`

## Docker Compose
A `docker-compose.yml` has been added to run Redis, Django web, Celery worker and frontend.
Run:
```bash
docker compose up --build
```

## MetaApi Mock Adapter
- `trading/adapters/metaapi_mock.py` simulates order execution and is used by the broadcast task for demo/testing.


## Payments (scaffolds included)
- Stripe Checkout endpoint: `POST /api/payments/stripe/create-session/`
- Stripe Connect onboarding: `GET /api/payments/stripe/connect/` (creates an Express account and returns onboarding URL)
- Stripe Connect webhook: `POST /api/payments/stripe/webhook-connect/` (simplified)
- PayPal & Flutterwave endpoints are scaffolded: implement SDK calls in `trading/payments.py`

Environment variables:
- `STRIPE_SECRET_KEY` — your Stripe secret key
- `STRIPE_PUBLISHABLE_KEY` — public key for frontend
- For Stripe Connect payouts, set up Stripe Connect and replace onboarding URLs accordingly.

## Invoices
- Generate and email invoice: `GET /api/invoices/generate-email/<invoice_id>/`
- Requires `weasyprint` for PDF generation and a configured email backend. By default Django's console email backend will print emails to console.

## Analytics
- Analytics dashboard available in frontend via the "Analytics" button.
- Endpoints:
  - `GET /api/analytics/master-earnings/<master_id>/`
  - `GET /api/analytics/slippage/<master_id>/`

