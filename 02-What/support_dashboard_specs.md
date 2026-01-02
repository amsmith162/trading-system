---
title: "Detailed Specification: Support Dashboard"
version: 1.0
status: Draft
---

### 1. Overview

The Support Dashboard is a dedicated web interface for the internal support team. Its purpose is to provide a clear, real-time view into the health of the system's background processes and to allow for manual intervention when automated processes fail. This dashboard is critical for ensuring system reliability and rapid incident response.

### 2. Core Components & Views

#### 2.1. Job Status Monitoring View
This is the main view of the dashboard, displaying the status of all critical background jobs.

*   **Monitored Jobs:**
    *   **MDX Data Fetch:** The job that retrieves EOD yield curves from the MDX system.
    *   **Cache Refresh:** The job that loads the fetched yield curves into the Redis cache.
    *   **EOD Trade Publishing:** The process that retries publishing any "Un-published" trades.
*   **Status Display:**
    *   Each job should have a clear status indicator (e.g., "Success", "Failed", "In Progress").
    *   Timestamp of the last successful run.
    *   Timestamp of the last failed run.
    *   A concise error message or log snippet in case of failure.

#### 2.2. Manual Intervention Controls
The dashboard must provide controls for the support team to manually manage background processes.

*   **"Re-trigger Cache Refresh" Button:**
    *   **Functionality:** This button allows the support team to manually initiate the entire data refresh process: fetch the latest curves from MDX, store them in the database, and load them into the Redis cache.
    *   **Use Case:** This is the primary tool to fix a "Red" system state during operational hours after a nightly failure has been investigated and resolved.
    *   **Safety:** The button should have a confirmation dialog to prevent accidental clicks.

### 3. Key Functionality

*   **Real-time Updates:** The dashboard should poll the backend at regular intervals (e.g., every 30 seconds) to refresh the status of the jobs.
*   **Alerting (Future Scope):** While not in the MVP, the dashboard should be designed to accommodate future integration with alerting systems (e.g., PagerDuty, Email alerts) for job failures.
*   **Authentication & Authorization:** Access to the dashboard must be restricted to authorized support personnel.

### 4. API Interactions

The dashboard will interact with a dedicated set of internal administrative APIs.

*   **`GET /api/admin/jobs/status`**:
    *   **Action:** Fetches the current status of all monitored background jobs.
    *   **Response:** A JSON object detailing the status, last run times, and any error messages for each job.
*   **`POST /api/admin/jobs/trigger/cache-refresh`**:
    *   **Action:** Sent when the support user clicks the "Re-trigger Cache Refresh" button.
    *   **Payload:** Empty body.
    *   **Response:** `202 Accepted` to indicate the job has been successfully triggered.

### 5. Dependencies

*   **Backend Services:** Requires access to an administrative API layer that can query the state of background jobs and trigger them on demand.
*   **Logging System:** Needs to be able to pull concise, relevant error logs to display to the support team.
