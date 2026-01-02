from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, DatabaseError
from pydantic import ValidationError
from shared_kernel.database import get_db
from shared_kernel.models import Trade
import logging

from ..models.dtos import TradeBookingRequestDTO, TradeBookingResponseDTO
from ..services.trade_service import TradeService
from ..infrastructure.repositories import TradeRepository
from ..infrastructure.messaging import KafkaProducerWrapper

router = APIRouter(prefix="/api/booking", tags=["Booking"])
logger = logging.getLogger(__name__)

# Dependency Injection
def get_trade_service(db: Session = Depends(get_db)):
    repo = TradeRepository(db)
    producer = KafkaProducerWrapper()
    return TradeService(repo, producer)

@router.post("/book", response_model=TradeBookingResponseDTO, status_code=202)
async def book_trade(request: TradeBookingRequestDTO, service: TradeService = Depends(get_trade_service)):
    """
    Books a new trade.
    
    Persists to DB as 'Unpublished', publishes to Kafka.
    
    Args:
        request: Trade booking request with trade details
        service: Injected trade service
        
    Returns:
        TradeBookingResponseDTO with trade ID and status
        
    Raises:
        HTTPException: 400 for validation errors, 409 for duplicates, 500 for server errors
    """
    try:
        # Map DTO to Domain Model
        trade_data = Trade(
            **request.trade_details.dict()
        )
        
        trade_id = await service.book_trade(trade_data)
        
        logger.info(f"Successfully booked trade {trade_id}")
        return TradeBookingResponseDTO(
            trade_id=trade_id,
            status="Accepted",
            message="Trade submitted for processing"
        )
    except ValidationError as e:
        logger.warning(f"Validation error booking trade: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid trade data: {str(e)}"
        )
    except IntegrityError as e:
        logger.error(f"Database integrity error: {e}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Trade ID already exists or violates database constraints"
        )
    except DatabaseError as e:
        logger.error(f"Database error: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database operation failed"
        )
    except Exception as e:
        logger.exception(f"Unexpected error booking trade: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while booking the trade"
        )
