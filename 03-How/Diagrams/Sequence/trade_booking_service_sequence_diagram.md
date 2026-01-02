# Trade Booking Service - Sequence Diagram (Python)

This diagram illustrates the workflow of booking a new trade (FastAPI + Async).

```mermaid
sequenceDiagram
    actor Trader
    participant TradeCaptureUI
    participant BookingRouter
    participant TradeService
    participant TradeRepository
    participant SQL_DB as Postgres/SQLServer
    participant KafkaProducer
    participant Kafka as Kafka Broker

    Trader->>+TradeCaptureUI: Click "Book Trade"
    TradeCaptureUI->>+BookingRouter: POST /api/booking/book (JSON)
    
    BookingRouter->>+TradeService: book_new_trade(TradeDetails)
    
    Note right of TradeService: 1. Initial Persistence
    TradeService->>+TradeRepository: create_trade(Status='Unpublished')
    TradeRepository->>+SQL_DB: INSERT INTO trades ...
    SQL_DB-->>-TradeRepository: Success
    TradeRepository-->>-TradeService: Success

    Note right of TradeService: 2. Async Publication
    TradeService->>+KafkaProducer: publish("trades.irs", JSON)
    KafkaProducer->>+Kafka: Produce Message
    
    alt Publish Success
        Kafka-->>-KafkaProducer: Ack
        KafkaProducer-->>-TradeService: Success
        
        Note right of TradeService: 3. Update Status
        TradeService->>+TradeRepository: update_status(id, 'Published')
        TradeRepository->>+SQL_DB: UPDATE trades ...
        SQL_DB-->>-TradeRepository: Success
    else Publish Failure
        Kafka-->>KafkaProducer: Error
        KafkaProducer-->>TradeService: Raise Exception
    end
    
    TradeService-->>-BookingRouter: trade_id
    BookingRouter-->>-TradeCaptureUI: 202 Accepted (trade_id)
    TradeCaptureUI-->>-Trader: "Trade Booked Successfully"
```
