from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import ValidationError
from ..models.dtos import PriceRequestDTO, PriceResponseDTO, RiskRequestDTO, RiskResponseDTO
from ..core.caf_wrapper import CafWrapper
from shared_kernel.models import YieldCurve
import logging

router = APIRouter(prefix="/api/valuation", tags=["Valuation"])
logger = logging.getLogger(__name__)

# Dependency Injection for CafWrapper
def get_caf_wrapper():
    return CafWrapper()

# Mock Dependency for Curve Repo (Since we haven't built Redis/DB fetch fully yet)
def get_mock_curve(currency: str) -> YieldCurve:
    return YieldCurve(
        currency=currency,
        as_of_date="2025-12-23",
        points=[]
    )

@router.post("/price", response_model=PriceResponseDTO)
async def price_trade(request: PriceRequestDTO, caf: CafWrapper = Depends(get_caf_wrapper)):
    """
    Calculates the Par Rate for a given trade.
    
    Args:
        request: Pricing request with trade details
        caf: CAF wrapper for pricing calculations
        
    Returns:
        PriceResponseDTO with calculated par rate
        
    Raises:
        HTTPException: 400 for validation errors, 500 for calculation errors
    """
    try:
        curve = get_mock_curve(request.trade_details.currency)
        par_rate = caf.calculate_par_rate(request.trade_details, curve)
        
        logger.info(f"Calculated par rate for trade {request.trade_details.trade_id}: {par_rate}")
        return PriceResponseDTO(
            trade_id=request.trade_details.trade_id,
            par_rate=par_rate
        )
    except ValidationError as e:
        logger.warning(f"Validation error in pricing: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid trade data: {str(e)}"
        )
    except Exception as e:
        logger.exception(f"Error calculating par rate: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to calculate par rate"
        )

@router.post("/risk", response_model=RiskResponseDTO)
async def calculate_risk(request: RiskRequestDTO, caf: CafWrapper = Depends(get_caf_wrapper)):
    """
    Calculates NPV and Delta for a given trade.
    
    Args:
        request: Risk request with trade details
        caf: CAF wrapper for risk calculations
        
    Returns:
        RiskResponseDTO with NPV and delta
        
    Raises:
        HTTPException: 400 for validation errors, 500 for calculation errors
    """
    try:
        curve = get_mock_curve(request.trade_details.currency)
        npv = caf.calculate_npv(request.trade_details, curve)
        delta = caf.calculate_delta(request.trade_details, curve)
        
        logger.info(f"Calculated risk for trade {request.trade_details.trade_id}: NPV={npv}, Delta={delta}")
        return RiskResponseDTO(
            trade_id=request.trade_details.trade_id,
            npv=npv,
            delta=delta
        )
    except ValidationError as e:
        logger.warning(f"Validation error in risk calculation: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid trade data: {str(e)}"
        )
    except Exception as e:
        logger.exception(f"Error calculating risk: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to calculate risk metrics"
        )
