# Trade Lifecycle State Diagram

This state machine diagram defines the valid states and transitions for a Trade entity within the system.

```mermaid
stateDiagram-v2
    [*] --> Unpublished : Trade Booked via UI
    
    state Unpublished {
        [*] --> Persisted : Saved to SQL
        Persisted --> Publishing : Sent to Kafka Producer
        Publishing --> RetryWait : Publish Failed
        RetryWait --> Publishing : Retry Job Triggered
    }

    Unpublished --> Published : Kafka Ack Received
    
    state Published {
        [*] --> Active : Trade Confirmed
        Active --> [*]
    }
    
    Unpublished --> Failed : Max Retries Exceeded
    Failed --> [*]

    note right of Unpublished
        Trades in this state are visible
        in the UI but flagged as 
        'Pending' or 'Un-published'.
    end note

    note right of Published
        Official state. Trade is 
        considered 'Live' and confirmed.
    end note

    note right of Failed
        Requires manual intervention
        by Support Team.
    end note
```
