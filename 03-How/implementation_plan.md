# Implementation Plan (Python Edition)

This document outlines the phased functionality-driven implementation plan for the OTC Derivative Booking & Risk Calculation System, adapted for a **Python (FastAPI)** technical stack.

---

## Phase 1: Architecture & Design Migration (Completed)

**Goal:** Pivot the architecture from .NET to Python, updating all design documents and diagrams.

### Checklist

- [x] **Documentation Update**
  - [x] Update `decision_architecture_document.md` (C# -> Python/FastAPI).
  - [x] Update `code_structure.md` (Python Monorepo).
  - [x] Update `implementation_plan.md` (Python Tooling).
  - [x] Refactor System Diagrams (Class/Sequence) for Python.

---

## Phase 2: Backend Foundation (Completed)

**Goal:** Establish the core Python project structure, virtual environment, and skeletons for all services.

### Checklist

- [x] **Infrastructure Setup**
  - [x] Initialize Python Virtual Environment (`venv`) & `requirements.txt`.
  - [x] Create Monorepo structure: `src/2-Services`, `src/3-Shared`.
- [x] **Service Skeletons**
  - [x] Create `SharedKernel` (Pydantic Models: `Trade`, `YieldCurve`).
  - [x] Create `ValuationService` (FastAPI).
  - [x] Create `TradeBookingService` (FastAPI).
  - [x] Create `NightlyDataJob` (Python Script).

---

## Phase 3: Core Implementation (Completed)

**Goal:** Implement the business logic, database layer, and C++ integration.

### Checklist

- [x] **Database Layer**
  - [x] SQLORM Models (`SQLAlchemy`) & Migrations (`Alembic`).
  - [x] `NightlyDataJob` persistence logic (Mock Data -> SQLite).
- [x] **Valuation Service**
  - [x] Implement `CtpesWrapper` to load C++ DLL (Mock Mode).
  - [x] API: `POST /api/valuation/price` (Par Rate).
  - [x] API: `POST /api/valuation/risk` (NPV, Delta).
- [x] **Trade Booking Service**
  - [x] API: `POST /api/booking/book`.
  - [x] Persistence: Save "Unpublished" trades.
  - [x] Messaging: Mock Kafka Producer.

---

## Phase 4: Frontend Integration (Completed)

**Goal:** Connect the React Frontend to the Python Backend services.

### Checklist

- [x] **React Application**
  - [x] Initialize `trade-capture-ui` using Vite (React).
  - [x] Install dependencies: `axios`, `react-router-dom`.
- [x] **Integration**
  - [x] Create `api.js` wrapper for Valuation and Booking APIs.
  - [x] Implement `TradeForm.jsx` to capture trade details.
  - [x] **CORS:** Configure FastAPI services (`Valuation`, `Booking`) to allow `localhost:5173`.
- [x] **Verification**
  - [x] End-to-End Test: UI -> API -> DB/DLL (Mock).

---

## Phase 5: Risk & Resilience (Next Steps)

**Goal:** Implement the "Red State/Green State" logic, risk calculations, and hardening.

### Checklist

- [ ] **System Health (Red/Green)**
  - [ ] Implement Health Check API in `shared_kernel`.
  - [ ] Enforce "Red State" (block pricing) if Redis data is stale (missing today's curves).
- [ ] **Support Dashboard**
  - [ ] Create `AdministrationService` (or endpoint) to view job status.
  - [ ] Add "Re-trigger Job" functionality.
