import ctypes
import os
import logging
from typing import Optional
from shared_kernel.models import TradeDetails, YieldCurve
from shared_kernel.config import settings

logger = logging.getLogger(__name__)

class CafWrapper:
    def __init__(self, dll_path: str = None):
        self.dll_path = dll_path or settings.caf_dll_path
        self._lib: Optional[ctypes.CDLL] = None
        self.mock_mode = settings.caf_mock_mode
        
        if self.mock_mode:
            logger.warning("⚠️  CAF WRAPPER RUNNING IN MOCK MODE - NOT FOR PRODUCTION USE")
            logger.warning(f"   Set CAF_MOCK_MODE=false in environment to use real pricing engine")
            return
        
        try:
            if os.path.exists(self.dll_path):
                self._lib = ctypes.CDLL(self.dll_path)
                self._setup_bindings()
                logger.info(f"Loaded CAF DLL from {self.dll_path}")
            else:
                logger.error(f"CAF DLL not found at {self.dll_path}. Falling back to MOCK MODE.")
                self.mock_mode = True
        except Exception as e:
            logger.error(f"Failed to load CAF DLL: {e}. Falling back to MOCK MODE.")
            self.mock_mode = True

    def _setup_bindings(self):
        """Define C types for the DLL functions."""
        # Example signature: float CalculateParRate(double notional, double fixedRate, ...)
        # This is strictly illustrative as per specs
        if self._lib:
            self._lib.CalculateParRate.argtypes = [ctypes.c_double, ctypes.c_double, ctypes.c_char_p]
            self._lib.CalculateParRate.restype = ctypes.c_double

            self._lib.CalculateNPV.argtypes = [ctypes.c_double, ctypes.c_double] # simplified
            self._lib.CalculateNPV.restype = ctypes.c_double

    def calculate_par_rate(self, trade: TradeDetails, curve: YieldCurve) -> float:
        """
        Calculates the Par Rate for a Swap.
        """
        if self.mock_mode:
            # Domain logic simulation
            base_rate = 0.03 # 3%
            if trade.currency == "USD": base_rate += 0.005
            if trade.term == "10Y": base_rate += 0.002
            return round(base_rate, 5)
        
        # Real DLL call would go here
        # return self._lib.CalculateParRate(...)
        return 0.0

    def calculate_npv(self, trade: TradeDetails, curve: YieldCurve) -> float:
        """
        Calculates Net Present Value.
        """
        if self.mock_mode:
            # Dummy random-ish NPV
            return round(trade.notional * 0.015 * (1 if trade.pay_receive == "Receive" else -1), 2)
            
        return 0.0  
        
    def calculate_delta(self, trade: TradeDetails, curve: YieldCurve) -> float:
        """
        Calculates DV01 (Delta).
        """
        if self.mock_mode:
            return round(trade.notional * 0.0001 * 4.5, 2) # Rough duration proxy
            
        return 0.0
