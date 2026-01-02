# Nightly Data Job - Class Diagram (Python)

This diagram represents the internal structure of the `NightlyDataJob` (Python Script).

```mermaid
classDiagram
    class MainScript {
        +main()
    }

    class MdxProvider {
        +get_eod_curves(date: date) : List[YieldCurve]
    }

    class CurveRepository {
        -db: Session
        -redis: Redis
        +save_to_db(curves: List[YieldCurve])
        +save_to_cache(curves: List[YieldCurve])
    }

    class Models {
        <<Pydantic/SQLAlchemy>>
        YieldCurve
        CurvePoint
    }

    MainScript --> MdxProvider : fetches data
    MainScript --> CurveRepository : persists data
    CurveRepository ..> Models : uses
```
