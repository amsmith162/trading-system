# OTC Trading System (Python Edition)

This is a **Python/FastAPI** implementation of the OTC Derivative Booking & Risk System.

## Architecture

* **Backend:** Python 3.12+, FastAPI, SQLAlchemy, Alembic.
* **Frontend:** React (Vite).
* **Database:** SQLite (`trading_system.db` in root).
* **Shared Kernel:** Pydantic models & DB Logic.

## Prerequisites

1. **Python 3.12+**
2. **Node.js 18+**

## Quick Start

We have provided a PowerShell script to start all services at once:

```powershell
.\start_all.ps1
```

This will launch:

1. **Valuation Service** on [http://localhost:8001](http://localhost:8001)
2. **Trade Booking Service** on [http://localhost:8002](http://localhost:8002)
3. **Frontend UI** on [http://localhost:5173](http://localhost:5173)

## Manual Startup

If you prefer to run services individually:

### 1. Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 2. Run Valuation Service

```powershell
python -m uvicorn src.2-Services.valuation_service.main:app --host 127.0.0.1 --port 8001 --reload
```

### 3. Run Trade Booking Service

```powershell
python -m uvicorn src.2-Services.trade_booking_service.main:app --host 127.0.0.1 --port 8002 --reload
```

### 4. Run Frontend

```powershell
cd src/1-Presentation/trade-capture-ui
npm run dev
```

## Database (`trading_system.db`)

The `trading_system.db` file in the root is the **SQLite database**.
It is automatically created and managed by:

1. **Alembic Migrations:** Creates the schema (Tables: `yield_curves`, `trades`, etc.).
2. **Nightly Data Job:** Populates it with mock market data.

You can view it using any SQLite viewer (e.g., DB Browser for SQLite).
