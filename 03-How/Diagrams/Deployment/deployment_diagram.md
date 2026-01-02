# Deployment Diagram

This diagram visualizes the physical and virtual deployment architecture of the system, highlighting the specific OS constraints for the Valuation Service.

```mermaid
graph TB
    subgraph "Kubernetes Cluster / Cloud Infrastructure"
        
        subgraph "Windows Node Pool"
            ValuationPod["Valuation Service Pod (Windows Container)"]
            CAF["CAF DLL (Native C++)"]
            ValuationPod -- "Hosts" --> CAF
        end

        subgraph "Linux Node Pool"
            BookingPod["Trade Booking Service Pod"]
            JobPod["Nightly Data Job (CronJob)"]
            UIPod["Trade Capture UI (React Host)"]
            
            BookingPod -- "Publishes to" --> KafkaCluster
        end
        
        subgraph "Data Persistence Layer"
            SQLServer[("Primary Database (SQL Server)")]
            Redis[("Redis Cache")]
        end
        
        subgraph "Message Bus"
            KafkaCluster["Kafka Cluster"]
        end

    end

    subgraph "External Systems"
        MDX["Market Data System (MDX)"]
        TR["Trade Repository (Downstream)"]
        User["Trader's Browser"]
    end

    %% Network Connections
    User -- "HTTPS" --> UIPod
    UIPod -- "REST / API" --> BookingPod
    UIPod -- "REST / API" --> ValuationPod
    
    ValuationPod -- "Reads Curves" --> Redis
    BookingPod -- "Persists Trades" --> SQLServer
    
    JobPod -- "Fetches Data" --> MDX
    JobPod -- "Writes Curves" --> SQLServer
    JobPod -- "Writes Curves" --> Redis
    
    KafkaCluster -- "Consumes" --> TR

    classDef windows fill:#e1f5fe,stroke:#01579b,stroke-width:2px;
    classDef linux fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px;
    classDef db fill:#fff3e0,stroke:#ef6c00,stroke-width:2px;
    
    class ValuationPod windows;
    class BookingPod,JobPod,UIPod linux;
    class SQLServer,Redis db;
```
