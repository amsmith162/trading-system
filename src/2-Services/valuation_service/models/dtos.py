from pydantic import BaseModel
from shared_kernel.models import TradeDetails

class PriceRequestDTO(BaseModel):
    trade_details: TradeDetails

class PriceResponseDTO(BaseModel):
    par_rate: float
    trade_id: str
    status: str = "Priced"

class RiskRequestDTO(BaseModel):
    trade_details: TradeDetails

class RiskResponseDTO(BaseModel):
    trade_id: str
    npv: float
    delta: float
