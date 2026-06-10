# Expense Tracker API

Personal expense tracker with smart alerts via n8n + Telegram/WhatsApp.

---

## Stack

- **Backend:** Python + FastAPI
- **Database:** SQLite (default) or PostgreSQL
- **Automation:** n8n
- **Alerts:** Telegram or WhatsApp via n8n webhook

---

## Features

### 1. Expense Capture (Manual Input)
Log expenses with amount, category, description, date, and type (one-time or subscription).

**Categories:** `Food`, `Subscriptions`, `Transport`, `Entertainment`, `Health`, `Other`

### 2. Subscription Monitoring
Mark any expense as a recurring subscription. Alert rules can trigger when a subscription cost exceeds or drops below a configured threshold (e.g. `< $100`).

### 3. Category Summary
Returns totals grouped by category. Supports filtering by date range (weekly / monthly).

### 4. Alert Rules
Configure rules such as:
- `IF category = Subscriptions AND amount > $50 → alert`
- `IF monthly total > $500 → alert`

Rules are stored in the database and evaluated on each new expense.

### 5. n8n Automation
When an alert rule is matched, FastAPI fires a webhook to n8n. n8n then sends a Telegram or WhatsApp message.

```
New expense → evaluate rules → webhook → n8n → Telegram/WhatsApp
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/expenses` | Add a new expense |
| `GET` | `/expenses` | List all expenses (filterable) |
| `GET` | `/expenses/summary` | Totals grouped by category |
| `POST` | `/alerts/rules` | Create an alert rule |
| `GET` | `/alerts/rules` | List all alert rules |

Full interactive docs available at `http://localhost:8000/docs` once the server is running.

---

## Project Structure

```
Automatization/
├── app/
│   ├── main.py              # FastAPI app entry point
│   ├── database.py          # DB connection + session
│   ├── models/
│   │   └── expense.py       # Expense + AlertRule DB models
│   ├── schemas/
│   │   └── expense.py       # Pydantic request/response schemas
│   └── routes/
│       ├── expenses.py      # Expense endpoints
│       └── alerts.py        # Alert rule endpoints
├── requirements.txt
├── .env.example
└── README.md
```

---

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

---

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | SQLAlchemy DB connection string | `sqlite:///./expenses.db` |
| `N8N_WEBHOOK_URL` | n8n webhook URL to trigger alerts | `http://localhost:5678/webhook/expense-alert` |

---

## Pending Implementation

The following are stubs that need to be completed:

| File | Task |
|------|------|
| `routes/expenses.py` | `POST /expenses` — save to DB, evaluate alert rules |
| `routes/expenses.py` | `GET /expenses` — query DB with optional filters |
| `routes/expenses.py` | `GET /expenses/summary` — aggregate totals by category |
| `routes/alerts.py` | `POST /alerts/rules` — save rule to DB |
| `routes/alerts.py` | `GET /alerts/rules` — list rules from DB |
| _(new file)_ | Alert engine — compare expense against active rules, fire n8n webhook if matched |
| _(new file)_ | n8n webhook trigger — HTTP POST to `N8N_WEBHOOK_URL` with alert payload |
