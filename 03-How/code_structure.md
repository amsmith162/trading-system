# Codebase Folder Structure

This document outlines the proposed folder structure for the OTC Derivative Booking & Risk Calculation System (Python Edition). The structure is designed for a Python monorepo using best practices for shared modules and microservices.

## Root Directory

```
/
├── .gitignore
├── README.md
├── requirements.txt          # Root level dev dependencies
├── docs/                     # General project documentation
└── src/                      # Source code for all services and UI
```

## `src` Directory

The `src` directory houses each distinct component of the system.

```
src/
├── 1-Presentation/
│   └── trade-capture-ui/     # React project (unchanged from .NET plan)
│
├── 2-Services/
│   ├── valuation-service/     # FastAPI Service
│   │   ├── main.py            # Entry point
│   │   ├── api/               # Routes and Controllers
│   │   ├── core/              # Config and Wrapper logic
│   │   └── models/            # Pydantic models
│   │
│   ├── trade-booking-service/ # FastAPI Service
│   │   ├── main.py
│   │   ├── api/
│   │   └── core/
│   │
│   └── nightly-data-job/      # Python Script / Cron Job
│       └── main.py
│
└── 3-Shared/
    └── shared-kernel/         # Python Package (Shared Models/Utils)
        ├── __init__.py
        ├── models.py          # Shared Pydantic Models (Trade, Curve)
        └── utils.py           # Common helpers
```

## Service Project Internal Structure (Example: `valuation-service`)

Each Python microservice will follow a clean architectural pattern:

```
src/Services/valuation-service/
├── main.py                     # App factory and entry point
├── requirements.txt            # Service-specific dependencies
├── api/
│   ├── __init__.py
│   ├── routes.py               # API Endpoints (Controllers)
│   └── deps.py                 # Dependency Injection (DB, Config)
├── core/
│   ├── __init__.py
│   ├── config.py               # Environment variables (Pydantic Settings)
│   └── caf_wrapper.py          # ctypes/cffi wrapper for C++ DLL
├── services/
│   ├── __init__.py
│   └── valuation_engine.py     # Business Logic
└── tests/
    ├── __init__.py
    └── test_valuation.py
```
