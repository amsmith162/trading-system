# System Health State Diagram

This diagram defines the Operational States of the system (Red/Green) based on the Nightly Data Job's execution.

```mermaid
stateDiagram-v2
    [*] --> RedState : System Startup (Default)

    state RedState {
        [*] --> Blocked
        Blocked --> ManualIntervention : Auto-Retry Failed
        note right of Blocked
            CRITICAL:
            - Pricing Disabled
            - Booking Disabled
            - Stale Data Warning shown
        end note
    }

    RedState --> GreenState : Nightly Data Job Success
    GreenState --> RedState : Data Stale (New Trading Day Started)

    state GreenState {
        [*] --> Operational
        note right of Operational
            HEALTHY:
            - Fresh Curves in Cache
            - Pricing Enabled
            - Booking Enabled
        end note
    }

    state NightlyDataJob {
        [*] --> Fetching : Triggered
        Fetching --> Validating : MDX Data Received
        Validating --> PersistingDB : Data Valid
        PersistingDB --> LoadingCache : DB Write Success
        LoadingCache --> Success : Redis Write Success
        
        Fetching --> Failure : API Error
        Validating --> Failure : Bad Data
        PersistingDB --> Failure : SQL Error
        LoadingCache --> Failure : Redis Error
    }

    RedState --> NightlyDataJob : Manual Re-trigger
    GreenState --> NightlyDataJob : Scheduled Run (Next Day)
    
    NightlyDataJob --> P_RedState : Failure
    NightlyDataJob --> P_GreenState : Success

    state join_state <<choice>>
    P_GreenState --> GreenState
    P_RedState --> RedState
```
