---
title: "Detailed Specification: Trade Booking Service"
version: 1.0
status: Draft
---

### 1. Overview

The Trade Booking Service is a core microservice that orchestrates the entire lifecycle of a trade post-submission. It is responsible for persisting the trade, ensuring its publication to downstream systems, and maintaining the official trade status.

### 2. Core Responsibilities

*   Receive and validate new trade booking requests from the Trade Capture UI.
*   Persist trades to the primary relational database.
*   Manage the publication status of a trade ("Un-published" vs. "Published").
*   Serialize trade data into the standard JSON format.
*   Publish confirmed trades to the bank-wide Kafka message broker.
*   Handle failures and retries for the publication process.

### 3. Workflow: New Trade Booking

1.  **Receive Request:** The service exposes an API endpoint to receive a booking request. The request payload contains the full economic details of the Vanilla Interest Rate Swap.
2.  **Initial Persist:** Upon receiving the request, the service immediately saves the trade to the primary database with an initial status of **"Un-published"**. This ensures no trade is lost even if the subsequent steps fail.
3.  **Serialization:** The service serializes the trade object into the contractually agreed-upon JSON schema for downstream systems.
4.  **Publish to Kafka:** The JSON message is published to the designated Kafka topic (e.g., `trades.irs.vanilla.new`).
5.  **Handle Publication Result:**
    *   **On Success:** If the message is successfully published to Kafka, the service updates the trade's status in the primary database from "Un-published" to **"Published"**.
    *   **On Failure:** If the Kafka publish fails (e.g., broker is down), the trade's status remains "Un-published". The service must log the error and initiate a retry mechanism.

### 4. Failure Handling & Retry Mechanism

*   A robust retry mechanism is required for failed Kafka publications.
*   The service should attempt to re-publish "Un-published" trades periodically (e.g., via a background job that runs every 5 minutes).
*   There should be a configurable limit on the number of retries to avoid indefinite attempts.
*   If a trade fails to publish after the maximum number of retries, it should be flagged for manual investigation (e.g., by sending an alert or marking it in the Support Dashboard).

### 5. API Endpoints

*   **`POST /api/booking/book`**:
    *   **Description:** The primary endpoint for booking a new trade.
    *   **Request Body:** A JSON object representing the trade to be booked.
        ```json
        {
          "notional": 10000000,
          "term": "10Y",
          "currency": "USD",
          "fixedRate": 1.5,
          "paymentFrequency": "6M",
          // ... other economic attributes
        }
        ```
    *   **Success Response:** `202 Accepted` - Indicates the request has been received and is being processed. The response should include the Trade ID.
    *   **Error Response:** `400 Bad Request` for invalid trade data, `500 Internal Server Error` for processing failures.

### 6. Data Models

*   **Trade Table (Primary Database):**
    *   `TradeID` (Primary Key)
    *   `Notional`
    *   `Term`
    *   `Currency`
    *   `FixedRate`
    *   `Status` (e.g., "Un-published", "Published", "Failed")
    *   `CreatedAt`, `UpdatedAt`
    *   ... other fields

*   **JSON Message (Kafka):**
    *   A standardized JSON representation of the trade, as agreed with downstream consumers.

### 7. Dependencies

*   **Primary Database (SQL Server/Postgres):** For trade persistence.
*   **Kafka:** For publishing trades to downstream systems.
*   **Trade Capture UI:** The upstream client that sends booking requests.
