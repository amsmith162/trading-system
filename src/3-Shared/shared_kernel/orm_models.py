from sqlalchemy import Column, Integer, String, Float, Date, DateTime, JSON, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class YieldCurveORM(Base):
    __tablename__ = "yield_curves"

    curve_id = Column(Integer, primary_key=True, index=True)
    curve_name = Column(String, nullable=False)
    as_of_date = Column(Date, nullable=False)
    currency = Column(String(3), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    points = relationship("CurvePointORM", back_populates="curve", cascade="all, delete-orphan")

    __table_args__ = (
        UniqueConstraint('curve_name', 'as_of_date', name='uq_curve_name_date'),
    )

class CurvePointORM(Base):
    __tablename__ = "curve_points"

    point_id = Column(Integer, primary_key=True, index=True)
    curve_id = Column(Integer, ForeignKey("yield_curves.curve_id"), nullable=False)
    term = Column(String(10), nullable=False)
    rate = Column(Float, nullable=False)
    
    curve = relationship("YieldCurveORM", back_populates="points")

class TradeORM(Base):
    __tablename__ = "trades"

    trade_id = Column(String, primary_key=True, index=True)
    notional = Column(Float, nullable=False)
    currency = Column(String(3), nullable=False)
    term = Column(String(10), nullable=False)
    fixed_rate = Column(Float, nullable=False)
    pay_frequency = Column(String(10), nullable=False)
    pay_receive = Column(String(10), nullable=False)
    day_count_convention = Column(String(20), nullable=False)
    trader_id = Column(String(100), nullable=False)
    counterparty = Column(String(100), nullable=False)
    trade_date = Column(Date, nullable=False)
    effective_date = Column(Date, nullable=False)
    maturity_date = Column(Date, nullable=False)
    
    status = Column(String(20), default="Unpublished", nullable=False)
    version = Column(Integer, default=1, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    events = relationship("TradeEventORM", back_populates="trade")

class TradeEventORM(Base):
    __tablename__ = "trade_events"

    event_id = Column(Integer, primary_key=True, index=True)
    trade_id = Column(String, ForeignKey("trades.trade_id"), nullable=False)
    event_type = Column(String(50), nullable=False)
    details = Column(String, nullable=True) # Storing JSON as string for simplicity
    timestamp = Column(DateTime, default=datetime.utcnow)

    trade = relationship("TradeORM", back_populates="events")
