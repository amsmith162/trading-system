# Architectural Decision Log

This document records the critical architectural decisions made for the OTC Derivative Booking & Risk Calculation System.

---

## Decision: Backend Technology Stack

- **ID:** TECH-STACK-2025-12-23
- **Date:** 2025-12-23
- **Urgency:** High

### Context

The previous default assumption was a .NET/C# stack. However, the team has decided to pivot to **Python**. A formal decision is required to select the specific Python framework and tools to ensure high performance and maintainability, especially given the low-latency requirements for pricing.

### Options Analysis

#### 1. Django (Full-Stack)

- **Pros:** Batteries-included, mature ORM, admin panel out-of-the-box.
- **Cons:** Sync by default (though async support exists), heavier footprint, "magic" can obscure logic.

#### 2. Flask (Micro-framework)

- **Pros:** Lightweight, flexible, easy to start.
- **Cons:** Lack of built-in structure leads to "spaghetti code" in large projects, async support is an add-on.

#### 3. FastAPI (Modern Async)

- **Pros:** Native async/await (high concurrency), Pydantic validation (strong typing), auto-generated OpenAPI docs, extremely high performance (Starlette based).
- **Cons:** Newer ecosystem than Django.

### Final Decision

**Python with FastAPI**

### Rationale

FastAPI is the clear choice for a modern, high-performance financial system. Its native asynchronous support is crucial for handling concurrent I/O (Database, Redis, Kafka) without blocking. Pydantic provides the strict data validation required for financial trades. The automatic OpenAPI documentation allows for easy integration with the React frontend and external consumers.

---

## Decision: Valuation Service DLL Hosting Strategy (Updated for Python)

- **ID:** VS-DLL-HOSTING-2025-12-23
- **Date:** 2025-12-23
- **Urgency:** High

### Context

The Valuation Service requires the integration of a proprietary C++ CAF DLL. With the move to Python, we must decide how to integrate this native code while maintaining stability.

### Options Analysis

#### 1. In-Process (ctypes / cffi)

- **Pros:** Fastest execution (direct memory access).
- **Cons:** A segfault in C++ kills the Python interpreter/process. GIL (Global Interpreter Lock) management is required.

#### 2. Out-of-Process (Sidecar)

- **Pros:** Isolation.
- **Cons:** IPC overhead (gRPC/HTTP).

### Final Decision

**In-Process Hosting via `ctypes`**

### Rationale

We will use Python's built-in `ctypes` library to load the DLL directly into the Python process. This maintains the "In-Process" philosophy from the previous C# decision to maximize performance. We acknowledge the risk that a DLL crash will terminate the uvicorn worker, but Kubernetes will handle the restart. `ctypes` is standard and requires no compilation step (unlike Cython).

---

## Decision: Asynchronous Trade Confirmation

*No change to logic. Implementation will use `aiokafka` for async message production.*

---

## Decision: Market Data Failure Handling

*No change to logic. "Red State" philosophy remains.*

---

## Decision: Front-End UI Technology

*No change. Multi-Page Application with React Components remains the choice, communicating with the Python backend via REST JSON APIs.*
