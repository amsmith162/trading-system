import time
import logging
import random
from datetime import date, datetime
from typing import List

from shared_kernel.database import SessionLocal
from shared_kernel.orm_models import YieldCurveORM, CurvePointORM
from shared_kernel.models import YieldCurve, CurvePoint
# import redis

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Mock Config
REDIS_URL = "redis://localhost:6379"

class NightlyJob:
    def __init__(self):
        self.db = SessionLocal()
        # self.redis = redis.from_url(REDIS_URL)

    def fetch_market_data(self, as_of_date: date) -> List[YieldCurve]:
        logger.info(f"Fetching market data for {as_of_date}...")
        # Mock MDX Response
        currencies = ["USD", "EUR", "GBP"]
        curves = []
        for ccy in currencies:
            points = [
                CurvePoint(term="1M", rate=0.03 + random.uniform(-0.001, 0.001)),
                CurvePoint(term="3M", rate=0.032 + random.uniform(-0.001, 0.001)),
                CurvePoint(term="6M", rate=0.034 + random.uniform(-0.001, 0.001)),
                CurvePoint(term="1Y", rate=0.036 + random.uniform(-0.001, 0.001)),
                CurvePoint(term="5Y", rate=0.04 + random.uniform(-0.001, 0.001)),
                CurvePoint(term="10Y", rate=0.045 + random.uniform(-0.001, 0.001)),
            ]
            curves.append(YieldCurve(currency=ccy, as_of_date=as_of_date, points=points))
        return curves

    def save_to_db(self, curves: List[YieldCurve]):
        logger.info("Persisting curves to Database...")
        try:
            for curve_data in curves:
                # Check for existing
                existing = self.db.query(YieldCurveORM).filter_by(
                    curve_name=f"{curve_data.currency}-LIBOR", 
                    as_of_date=curve_data.as_of_date
                ).first()
                if existing:
                    logger.info(f"Curve {existing.curve_name} for {existing.as_of_date} already exists. Skipping.")
                    continue

                curve_orm = YieldCurveORM(
                    curve_name=f"{curve_data.currency}-LIBOR", # Simplified naming
                    as_of_date=curve_data.as_of_date,
                    currency=curve_data.currency
                )
                self.db.add(curve_orm)
                self.db.flush() # Get ID

                for point in curve_data.points:
                    point_orm = CurvePointORM(
                        curve_id=curve_orm.curve_id,
                        term=point.term,
                        rate=point.rate
                    )
                    self.db.add(point_orm)
            
            self.db.commit()
            logger.info("Database persistence complete.")
        except Exception as e:
            self.db.rollback()
            logger.error(f"Database error: {e}")
            raise

    def save_to_cache(self, curves: List[YieldCurve]):
        logger.info("Loading curves into Redis Cache...")
        try:
            # for curve in curves:
            #     key = f"curve:{curve.currency}"
            #     self.redis.set(key, curve.json())
            logger.info("[MOCK] Redis cache updated.")
        except Exception as e:
            logger.error(f"Redis error: {e}")

    def run(self):
        try:
            today = date.today()
            curves = self.fetch_market_data(today)
            self.save_to_db(curves)
            self.save_to_cache(curves)
            logger.info("Nightly Job completed successfully.")
        finally:
            self.db.close()

if __name__ == "__main__":
    job = NightlyJob()
    job.run()
