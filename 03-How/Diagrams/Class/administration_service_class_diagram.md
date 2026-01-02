# Administration Service - Class Diagram

This diagram represents the structure of the `AdministrationService`, which acts as the backend for the Support Dashboard.

```mermaid
classDiagram
    class AdminController {
        +GetJobStatus() : IActionResult
        +TriggerCacheRefresh() : IActionResult
    }

    class IJobInformationService {
        +GetAllJobStatusesAsync() : Task<List<JobStatus>>
        +TriggerJobAsync(string jobName) : Task
    }

    class JobInformationService {
        -IJobRepository _jobRepository
        -IJobScheduler _jobScheduler
        +GetAllJobStatusesAsync() : Task<List<JobStatus>>
        +TriggerJobAsync(string jobName) : Task
    }

    class IJobRepository {
        +GetLatestExecutionAsync(string jobName) : Task<JobExecutionRecord>
    }

    class JobRepository {
        -DbContext _context
        +GetLatestExecutionAsync(string jobName) : Task<JobExecutionRecord>
    }

    class IJobScheduler {
        +TriggerNowAsync(string jobName) : Task
    }

    class KubernetesJobScheduler {
        -IKubernetesClient _k8sClient
        +TriggerNowAsync(string jobName) : Task
    }

    class JobStatus {
        +string JobName
        +string LastRunStatus
        +DateTime LastRunTime
        +string LastError
    }

    AdminController --> IJobInformationService
    JobInformationService ..|> IJobInformationService
    JobInformationService --> IJobRepository
    JobInformationService --> IJobScheduler
    JobRepository ..|> IJobRepository
    KubernetesJobScheduler ..|> IJobScheduler
    JobInformationService ..> JobStatus : returns
```
