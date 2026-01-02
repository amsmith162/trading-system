# Nightly Data Job - Sequence Diagram (Python)

This diagram illustrates the sequence of operations for the nightly data refresh (Python Script).

```mermaid
sequenceDiagram
    participant CronJob
    participant MainScript
    participant MdxProvider
    participant MDX_API as MDX System
    participant CurveRepository
    participant SQL_DB
    participant Redis

    CronJob->>+MainScript: python main.py
    MainScript->>+MdxProvider: get_eod_curves(today)
    
    MdxProvider->>+MDX_API: GET /api/marketdata/curves
    alt Success
        MDX_API-->>-MdxProvider: JSON
        MdxProvider-->>-MainScript: List[YieldCurve]
    else Failure
        MDX_API-->>MdxProvider: 500
        MdxProvider-->>MainScript: Raise Exception
        MainScript->>MainScript: Log & Exit (1)
    end

    MainScript->>+CurveRepository: save_to_db(curves)
    CurveRepository->>+SQL_DB: INSERT ...
    SQL_DB-->>-CurveRepository: Success
    CurveRepository-->>-MainScript: Success

    MainScript->>+CurveRepository: save_to_cache(curves)
    CurveRepository->>+Redis: SET curve:{currency}
    Redis-->>-CurveRepository: Success
    CurveRepository-->>-MainScript: Success

    MainScript-->>-CronJob: Exit (0)
```
