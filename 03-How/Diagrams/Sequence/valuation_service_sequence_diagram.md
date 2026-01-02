# Valuation Service - Sequence Diagram (Python)

This diagram illustrates the flow for pre-trade pricing (FastAPI).

```mermaid
sequenceDiagram
    actor Client
    participant ValuationRouter
    participant ValuationService
    participant CurveRepository
    participant Redis
    participant CafWrapper
    participant CafDll as CAF DLL (C++)

    Client->>+ValuationRouter: POST /api/valuation/price (JSON)
    ValuationRouter->>+ValuationService: get_par_rate(TradeDetails)
    ValuationService->>+CurveRepository: get_curve(currency)
    CurveRepository->>+Redis: GET curve:{currency}
    Redis-->>-CurveRepository: JSON Data
    CurveRepository-->>-ValuationService: YieldCurve Model
    ValuationService->>+CafWrapper: calculate_par_rate(TradeDetails, YieldCurve)
    CafWrapper->>+CafDll: ctypes_call(...)
    CafDll-->>-CafWrapper: par_rate (float)
    CafWrapper-->>-ValuationService: float
    ValuationService-->>-ValuationRouter: PriceResponseDTO
    ValuationRouter-->>-Client: 200 OK (JSON)
```
