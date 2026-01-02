# Administration Service - Sequence Diagram

This diagram illustrates the flow for retrieving job status and manually triggering the Nightly Data Job.

```mermaid
sequenceDiagram
    actor SupportUser
    participant DashboardUI
    participant AdminController
    participant JobService
    participant JobRepo
    participant SQL_DB
    participant JobScheduler
    participant K8s_Cluster

    %% --- View Status Flow ---
    SupportUser->>+DashboardUI: View Dashboard
    DashboardUI->>+AdminController: GET /api/admin/jobs/status
    AdminController->>+JobService: GetAllJobStatusesAsync()
    JobService->>+JobRepo: GetLatestExecutionAsync("NightlyDataJob")
    JobRepo->>+SQL_DB: SELECT * FROM JobHistory...
    SQL_DB-->>-JobRepo: JobExecutionRecord
    JobRepo-->>-JobService: JobExecutionRecord
    JobService-->>-AdminController: List<JobStatus>
    AdminController-->>-DashboardUI: JSON Data
    DashboardUI-->>-SupportUser: Display Status (Green/Red)

    %% --- Manual Trigger Flow ---
    SupportUser->>+DashboardUI: Click "Re-trigger Cache Refresh"
    DashboardUI->>+AdminController: POST /api/admin/jobs/trigger/cache-refresh
    AdminController->>+JobService: TriggerJobAsync("NightlyDataJob")
    JobService->>+JobScheduler: TriggerNowAsync("NightlyDataJob")
    
    note right of JobScheduler
        Interacts with Infrastructure
        (e.g., K8s API) to start the job
    end note
    
    JobScheduler->>+K8s_Cluster: Create Job / Spawn Pod
    K8s_Cluster-->>-JobScheduler: 201 Created
    
    JobScheduler-->>-JobService: Success
    JobService-->>-AdminController: Success
    AdminController-->>-DashboardUI: 202 Accepted
    DashboardUI-->>-SupportUser: Toast: "Job Triggered"
```
