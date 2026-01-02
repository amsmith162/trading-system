# Valuation Service - Class Diagram (Python)

This diagram represents the internal structure of the `ValuationService` (FastAPI).

```mermaid
classDiagram
    direction TB

    class ValuationController {
        <<FastAPI Router>>
        +price(request: PriceRequestDTO) : PriceResponseDTO
        +calculate_risk(request: RiskRequestDTO) : RiskResponseDTO
    }

    class ValuationService {
        -curve_repository: CurveRepository
        -caf_wrapper: CafWrapper
        +get_par_rate(details: TradeDetails) : float
        +calculate_risk_metrics(trades: List[TradeDetails]) : List[RiskResult]
    }

    class CurveRepository {
        -redis: Redis
        +get_curve(currency: str) : YieldCurve
    }

    class CafWrapper {
        <<ctypes>>
        +calculate_par_rate(details: TradeDetails, curve: YieldCurve) : float
        +calculate_npv(details: TradeDetails, curve: YieldCurve) : float
    }

    class PydanticModels {
        <<Pydantic>>
        PriceRequestDTO
        PriceResponseDTO
        TradeDetails
        YieldCurve
    }

    %% --- Relationships ---
    ValuationController ..> ValuationService : calls
    ValuationService ..> CurveRepository : dependencies
    ValuationService ..> CafWrapper : dependencies
    
    note for CafWrapper "Uses 'ctypes' to load C++ DLL"
```
