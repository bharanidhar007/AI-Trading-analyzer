# DB Schema (core tables)

- **User** (Django auth_user)
  - username, email, password, ...

- **MasterProfile**
  - user_id (FK), payout_account, commission_pct

- **CopyProfile**
  - user_id (FK), lot_multiplier, equity_stop_pct, max_daily_loss, is_paused, stripe_customer_id

- **BrokerAccount**
  - owner_id (FK to User), broker_type, account_id, api_credentials (json), is_active

- **MasterTrade**
  - master_id (FK User), broker_account_id (FK), symbol, side, size, entry_price, stoploss, takeprofit, open_time, close_time, external_order_id, status

- **FollowerTrade**
  - copy_profile_id (FK), master_trade_id (FK), follower_order_id, executed_price, slippage, status, executed_time

- **Subscription**
  - user_id (FK), plan_id, stripe_subscription_id, status, next_billing_date

- **Invoice**
  - user_id (FK), amount, currency, stripe_invoice_id, pdf_path, paid, created_at

- **TradeExecutionLog**
  - master_trade_id (FK), follower_id (FK to CopyProfile), latency_ms, slippage_pips, exec_result, error_message
