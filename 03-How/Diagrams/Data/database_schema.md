# Database Schema Design

This document defines the database schema for the OTC Derivative Booking & Risk Calculation System.

## Overview

The system uses a **Microsoft SQL Server** database as the primary source of truth.

* **Trades**: Stores all trade logic and lifecycle events.
* **MarketData**: Stores historical and current EOD yield curves.

---

## 1. Market Data Tables (Yield Curves)

### `YieldCurves`

Stores the metadata for a yield curve (e.g., USD-LIBOR-3M for Date 2025-10-04).

```sql
CREATE TABLE YieldCurves (
    CurveId INT PRIMARY KEY IDENTITY(1,1),
    CurveName NVARCHAR(100) NOT NULL,        -- e.g., 'USD-LIBOR-3M'
    AsOfDate DATE NOT NULL,                  -- The date for which these rates are valid
    Currency NVARCHAR(3) NOT NULL,           -- e.g., 'USD'
    CreatedAt DATETIME2 DEFAULT SYSUTCDATE(),
    CONSTRAINT UQ_CurveName_AsOfDate UNIQUE (CurveName, AsOfDate)
);
```

### `CurvePoints`

Stores the actual rate data points for a specific curve.

```sql
CREATE TABLE CurvePoints (
    PointId INT PRIMARY KEY IDENTITY(1,1),
    CurveId INT NOT NULL,
    Term NVARCHAR(10) NOT NULL,              -- e.g., '1M', '1Y', '10Y'
    Rate DECIMAL(18, 10) NOT NULL,           -- The rate value (e.g., 0.045 for 4.5%)
    ConstraintOrder INT NOT NULL,            -- For sorting (e.g., 1 for 1M, 2 for 3M...)
    FOREIGN KEY (CurveId) REFERENCES YieldCurves(CurveId) ON DELETE CASCADE
);
```

---

## 2. Trade Booking Tables

### `Trades`

Stores the economic details and current status of a Vanilla Interest Rate Swap.

```sql
CREATE TABLE Trades (
    TradeId NVARCHAR(50) PRIMARY KEY,        -- Generated UUID
    
    -- Economic Details
    Notional DECIMAL(18, 2) NOT NULL,
    Currency NVARCHAR(3) NOT NULL,
    Term NVARCHAR(10) NOT NULL,              -- e.g., '5Y'
    FixedRate DECIMAL(18, 10) NOT NULL,
    PaymentFrequency NVARCHAR(10) NOT NULL,  -- e.g., '6M', '3M'
    PayReceive NVARCHAR(10) NOT NULL,        -- 'Pay' or 'Receive'
    DayCountConvention NVARCHAR(20) NOT NULL, -- e.g., 'ACT/360'
    
    -- Metadata
    TraderId NVARCHAR(100) NOT NULL,
    Counterparty NVARCHAR(100) NOT NULL,
    TradeDate DATE NOT NULL,
    EffectiveDate DATE NOT NULL,
    MaturityDate DATE NOT NULL,

    -- System Status
    Status NVARCHAR(20) NOT NULL DEFAULT 'Un-published', -- 'Un-published', 'Published'
    Version INT NOT NULL DEFAULT 1,
    
    CreatedAt DATETIME2 DEFAULT SYSUTCDATE(),
    UpdatedAt DATETIME2 DEFAULT SYSUTCDATE()
);
```

### `TradeEvents` (Audit Trail)

Tracks lifecycle events for audit purposes.

```sql
CREATE TABLE TradeEvents (
    EventId INT PRIMARY KEY IDENTITY(1,1),
    TradeId NVARCHAR(50) NOT NULL,
    EventType NVARCHAR(50) NOT NULL,         -- e.g., 'Created', 'Published', 'Amended'
    Details NVARCHAR(MAX) NULL,              -- JSON or text details
    Timestamp DATETIME2 DEFAULT SYSUTCDATE(),
    FOREIGN KEY (TradeId) REFERENCES Trades(TradeId)
);
```

---

## 3. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    YieldCurves ||--|{ CurvePoints : "contains"
    
    YieldCurves {
        int CurveId PK
        string CurveName
        date AsOfDate
        string Currency
    }

    CurvePoints {
        int PointId PK
        int CurveId FK
        string Term
        decimal Rate
        int ConstraintOrder
    }

    Trades ||--|{ TradeEvents : "has history"

    Trades {
        string TradeId PK
        decimal Notional
        string Currency
        string Term
        decimal FixedRate
        string Status
    }

    TradeEvents {
        int EventId PK
        string TradeId FK
        string EventType
        datetime Timestamp
    }
```
