from typing import List, Optional
from datetime import date, datetime, timezone
from pydantic import BaseModel, Field, validator, field_validator
from decimal import Decimal

class CurvePoint(BaseModel):
    term: str
    rate: float

class YieldCurve(BaseModel):
    currency: str
    as_of_date: date
    points: List[CurvePoint]

class TradeDetails(BaseModel):
    trade_id: str = Field(..., description="Unique Trade ID", pattern=r'^TRD-\d+$')
    notional: float = Field(..., gt=0, description="Notional amount must be positive")
    currency: str = Field(..., pattern=r'^[A-Z]{3}$', description="ISO 4217 currency code")
    term: str = Field(..., pattern=r'^\d+[MY]$', description="Term in months (M) or years (Y), e.g., '6M' or '10Y'")
    fixed_rate: float = Field(..., ge=0, le=1, description="Fixed rate as decimal (0-1)")
    pay_frequency: str = Field(..., description="Payment frequency")
    pay_receive: str = Field(..., pattern=r'^(Pay|Receive)$', description="Pay or Receive fixed")
    day_count_convention: str = Field(..., description="Day count convention")
    counterparty: str = Field(..., min_length=1, max_length=100, description="Counterparty name")
    trade_date: date = Field(..., description="Trade date")
    effective_date: date = Field(..., description="Effective date")
    maturity_date: date = Field(..., description="Maturity date")
    
    @field_validator('currency')
    @classmethod
    def validate_currency(cls, v: str) -> str:
        """Validate currency is in supported list."""
        valid_currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CHF', 'CAD', 'AUD']
        if v not in valid_currencies:
            raise ValueError(f'Currency must be one of {valid_currencies}')
        return v
    
    @field_validator('pay_frequency')
    @classmethod
    def validate_pay_frequency(cls, v: str) -> str:
        """Validate payment frequency."""
        valid_frequencies = ['Annual', 'Semi-Annual', 'Quarterly', 'Monthly']
        if v not in valid_frequencies:
            raise ValueError(f'Pay frequency must be one of {valid_frequencies}')
        return v
    
    @field_validator('day_count_convention')
    @classmethod
    def validate_day_count(cls, v: str) -> str:
        """Validate day count convention."""
        valid_conventions = ['30/360', 'ACT/360', 'ACT/365', 'ACT/ACT']
        if v not in valid_conventions:
            raise ValueError(f'Day count convention must be one of {valid_conventions}')
        return v
    
    @field_validator('maturity_date')
    @classmethod
    def validate_maturity_date(cls, v: date, info) -> date:
        """Ensure maturity date is after effective date."""
        if 'effective_date' in info.data and v <= info.data['effective_date']:
            raise ValueError('Maturity date must be after effective date')
        return v

class Trade(TradeDetails):
    status: str = Field(default="Unpublished", pattern=r'^(Unpublished|Published|Cancelled)$')
    version: int = Field(default=1, ge=1)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class TradeEvent(BaseModel):
    event_id: Optional[int] = None
    trade_id: str = Field(..., pattern=r'^TRD-\d+$')
    event_type: str = Field(..., description="Event type")
    details: Optional[str] = None
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    
    @field_validator('event_type')
    @classmethod
    def validate_event_type(cls, v: str) -> str:
        """Validate event type."""
        valid_types = ['STATUS_CHANGE', 'AMENDMENT', 'CANCELLATION', 'SETTLEMENT']
        if v not in valid_types:
            raise ValueError(f'Event type must be one of {valid_types}')
        return v
