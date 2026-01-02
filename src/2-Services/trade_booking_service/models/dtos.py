from pydantic import BaseModel
from shared_kernel.models import TradeDetails

class TradeBookingRequestDTO(BaseModel):
    trade_details: TradeDetails

class TradeBookingResponseDTO(BaseModel):
    trade_id: str
    status: str
    message: str
