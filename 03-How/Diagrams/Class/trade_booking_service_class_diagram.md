# Trade Booking Service - Class Diagram (Python)

This diagram represents the internal structure of the `TradeBookingService` (FastAPI).

```mermaid
classDiagram
    class BookingRouter {
        <<FastAPI Router>>
        +book_trade(trade: TradeRequest) : TradeResponse
    }

    class TradeService {
        -repository: TradeRepository
        -producer: KafkaProducer
        +book_new_trade(trade: TradeDetails) : str
    }

    class TradeRepository {
        -db: AsyncSession
        +create_trade(trade: Trade) : None
        +update_status(id: str, status: str) : None
    }

    class KafkaProducer {
        <<aiokafka>>
        +publish(topic: str, message: dict) : None
    }

    class SQLAlchemyModels {
        <<SQLAlchemy>>
        Trade
        TradeEvent
    }

    BookingRouter --> TradeService
    TradeService --> TradeRepository
    TradeService --> KafkaProducer
    TradeRepository ..> SQLAlchemyModels : persists
```
