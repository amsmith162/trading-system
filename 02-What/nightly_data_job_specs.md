---
title: "Detailed Specification: Nightly Data Job"
version: 1.0
status: Draft
---

### 1. Overview

The Nightly Data Job is the automated, mission-critical background process responsible for refreshing the system's market data. Its successful execution is the prerequisite for the entire system to be in a "Green State" (healthy and operational). A failure in this job results in a "Red State", disabling all pricing and booking functionality.

### 2. Core Responsibilities

*   Fetch the latest End-of-Day (EOD) yield curves from the upstream Market Data System (MDX).
*   Persist the fetched curves into the primary relational database, which serves as the master repository and historical record.
*   Load the newly fetched curves into the in-memory Redis cache to ensure high-speed access for the Valuation Service.
*   Log its execution status (success or failure) for monitoring by the Support Dashboard.
*   Trigger alerts if any step in the process fails.

### 3. Workflow (Sequence of Operations)

The job must execute as a transactional, multi-step process. A failure at any step should halt the process and report an error.

1.  **Initiate:** The job is triggered by a scheduler at a fixed time every day (e.g., after the market data provider has officially published the EOD rates).
2.  **Fetch from MDX:**
    *   The job makes a REST API call to the MDX system to request the latest EOD yield curves for all required currencies.
    *   **Failure Condition:** If the API call fails (e.g., network error, MDX is unavailable, returns a non-200 status code), the job logs the error and terminates.
3.  **Validate Data:**
    *   The job performs a basic sanity check on the received data to ensure it is not malformed or obviously incorrect (e.g., checks for presence of key data points).
    *   **Failure Condition:** If validation fails, the job logs the error and terminates.
4.  **Persist to Primary Database:**
    *   The validated yield curves are written to the master yield curve table in the primary SQL database. This serves as the permanent source of truth.
    *   **Failure Condition:** If the database write fails, the job logs the error and terminates.
5.  **Load to Redis Cache:**
    *   Once the curves are safely persisted in the database, the job connects to the Redis cache.
    *   It clears any old curve data and loads the new EOD curves into the cache, using a predefined key structure (e.g., `curve:usd:eod`).
    *   **Failure Condition:** If the Redis write fails, the job logs the error and terminates.
6.  **Log Success:** If all steps are completed successfully, the job logs a final success message and updates its status in a monitoring table that the Support Dashboard can read.

### 4. Failure Handling & System State

*   Any failure in this job is a critical event.
*   The job's failure is the direct trigger for the system-wide "Red State".
*   The error logging must be comprehensive, providing enough detail for the support team to diagnose the problem (e.g., "Failed to connect to MDX at [URL]", "Database write failed for [CurveName]").

### 5. Manual Trigger

*   The job must be designed to be idempotent and re-runnable.
*   It must be possible to trigger this job manually via an administrative API endpoint, which is used by the "Re-trigger Cache Refresh" button on the Support Dashboard. A manual trigger will execute the exact same workflow as the scheduled nightly run.

### 6. Dependencies

*   **MDX System:** The upstream source of market data, accessible via a REST API.
*   **Primary Database (SQL Server/Postgres):** The master repository for storing curves.
*   **In-Memory Cache (Redis):** The high-speed data store for the Valuation Service.
*   **Scheduler:** A system (like cron, Kubernetes CronJob, or a built-in application scheduler) to trigger the job automatically.
