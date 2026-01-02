from shared_kernel.models import Trade
from ..infrastructure.repositories import TradeRepository
from ..infrastructure.messaging import KafkaProducerWrapper
import logging

logger = logging.getLogger(__name__)

class TradeService:
    def __init__(self, repository: TradeRepository, producer: KafkaProducerWrapper):
        self.repository = repository
        self.producer = producer

    async def book_trade(self, trade_data: Trade) -> str:
        # 1. Persist as Unpublished
        logger.info(f"Booking trade {trade_data.trade_id} with status Unpublished")
        self.repository.create(trade_data, status="Unpublished")

        # 2. Publish to Kafka
        logger.info(f"Publishing trade {trade_data.trade_id} to Kafka")
        await self.producer.publish("trades.irs", trade_data.dict(exclude={'created_at', 'updated_at'}))
        
        # 3. Simulate Async ACK for now (In real life this happens in a consumer)
        # For prototype speed, we'll auto-ack here or let the consumer do it.
        # Let's adhere to the sequence diagram: The Service returns "Accepted" 
        # and the Consumer triggers the status update later.
        # BUT, for this phase, we might not run a separate consumer process.
        # So we will simulate a "Mock ACK" immediately for demo purposes.
        self.repository.update_status(trade_data.trade_id, "Published")

        return trade_data.trade_id
