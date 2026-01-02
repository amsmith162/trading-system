from sqlalchemy.orm import Session
from sqlalchemy.future import select
from shared_kernel.orm_models import TradeORM, TradeEventORM
from shared_kernel.models import Trade
from datetime import datetime

class TradeRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, trade_data: Trade, status="Unpublished"):
        trade_orm = TradeORM(
            trade_id=trade_data.trade_id,
            notional=trade_data.notional,
            currency=trade_data.currency,
            term=trade_data.term,
            fixed_rate=trade_data.fixed_rate,
            pay_frequency=trade_data.pay_frequency,
            pay_receive=trade_data.pay_receive,
            day_count_convention=trade_data.day_count_convention,
            trader_id="default_trader", # Mock
            counterparty=trade_data.counterparty,
            trade_date=trade_data.trade_date,
            effective_date=trade_data.effective_date,
            maturity_date=trade_data.maturity_date,
            status=status,
            version=1
        )
        self.db.add(trade_orm)
        self.db.commit()
        self.db.refresh(trade_orm)
        return trade_orm

    def update_status(self, trade_id: str, new_status: str):
        trade = self.db.query(TradeORM).filter(TradeORM.trade_id == trade_id).first()
        if trade:
            trade.status = new_status
            trade.updated_at = datetime.utcnow()
            event = TradeEventORM(
                trade_id=trade_id,
                event_type="STATUS_CHANGE",
                details=f"Status changed to {new_status}"
            )
            self.db.add(event)
            self.db.commit()
