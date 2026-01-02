```mermaid
flowchart TD
    subgraph "User Interfaces"
        A["Trade Capture UI"]
        J["Support Dashboard"]
    end

    subgraph "Core Services (Microservices)"
        B["Trade Booking Service"]
        C["Valuation Service (C# Windows Container)"]
    end

    subgraph "Data Stores"
        D["Primary Database (SQL/Postgres)"]
        E["In-Memory Cache (Redis)"]
    end

    subgraph "External Systems & Libraries"
        F["MDX Market Data (REST API)"]
        G["Kafka Message Broker"]
        H["Proprietary C++ CAF Pricing DLL"]
    end

    subgraph "Actors"
        I["Trader"]
        K["Support Team"]
    end

    NightlyJob["Nightly Data Job"]

    I -- "1. Enters Trade Details & Requests Price" --> A
    A -- "2. Price Request (Trade Economics)" --> C
    C -- "3. Retrieves EOD Yield Curve" --> E
    C -- "4. Passes Trade & Curve data" --> H
    H -- "5. Returns Calculated Par Rate (Price)" --> C
    C -- "6. Returns Price to UI" --> A
    A -- "7. Displays Price" --> I
    I -- "8. Accepts Rate & Clicks 'Book'" --> A
    A -- "9. Book Trade Request" --> B
    B -- "10. Saves Trade as 'Un-published'" --> D
    B -- "11. Publishes Trade as JSON" --> G
    G -- "On Success" --> B
    B -- "12. Updates Trade to 'Published'" --> D

    I -- "Requests Trade List" --> A
    A -- "Requests NPV/Delta Calculation" --> C
    C -- "Calculates NPV/Delta for trades" --> A
    A -- "Displays Trade Blotter with Risk Values" --> I

    F -- "1. Source for EOD Yield Curves" --> NightlyJob
    NightlyJob -- "2. Stores Curves in Master Repository" --> D
    NightlyJob -- "3. Loads Curves into Cache" --> E

    K -- "Monitors job status" --> J
    J -- "Displays Job Status" --> K
    K -- "Manually re-triggers failed jobs" --> J
    J -- "Sends command to re-trigger" --> NightlyJob
```