---
title: "Detailed Specification: Valuation Service"
version: 1.0
status: Draft
---

### 1. Overview

The Valuation Service is a specialized microservice dedicated to all pricing and risk calculation logic. It acts as a wrapper for the bank's proprietary C++ pricing library (Common Analytics Framework - CAF), exposing its functionality via a modern REST API. This service is critical for both pre-trade pricing and post-trade risk valuation.

### 2. Core Responsibilities

*   Provide a RESTful API for pricing new Vanilla Interest Rate Swaps.
*   Provide a RESTful API for calculating risk measures (NPV and Delta) for existing trades.
*   Integrate with the proprietary C++ CAF library (DLL) for all financial calculations.
*   Retrieve End-of-Day (EOD) yield curves from the in-memory Redis cache for high-performance calculations.
*   Decouple the core application from the specifics of the C++ pricing library.

### 3. Technical & Architectural Constraints

*   **Host Environment:** Due to the dependency on the C++ DLL, this service **must** be a **C# microservice hosted in a Windows container**. This is a non-negotiable architectural constraint.
*   **Performance:** All calculation requests must be processed with minimal latency to meet the sub-2-second end-to-end pricing requirement.

### 4. Workflows

#### 4.1. Pre-Trade Pricing (Calculating Par Rate)

1.  **Receive Request:** The service receives a request on its `/price` endpoint containing the economic attributes of a new swap.
2.  **Fetch Curve:** It identifies the required yield curve based on the trade's currency and retrieves the curve data from the **Redis Cache**.
3.  **Call CAF Library:** It invokes the appropriate function within the CAF DLL, passing the trade details and the yield curve data.
4.  **Return Result:** The CAF library calculates the par rate for the fixed leg of the swap. The Valuation Service receives this value and returns it in the API response.

#### 4.2. Post-Trade Risk Calculation (NPV & Delta)

1.  **Receive Request:** The service receives a request (e.g., from the Trade Capture UI's blotter) to calculate NPV and Delta for one or more existing trades.
2.  **Fetch Curve:** It retrieves the current EOD yield curve from the **Redis Cache**.
3.  **Call CAF Library:** For each trade, it calls the relevant functions in the CAF DLL to calculate the Net Present Value (NPV) and Delta (DV01/PV01).
4.  **Return Results:** The service aggregates the results and returns the calculated values to the caller.

### 5. API Endpoints

*   **`POST /api/valuation/price`**:
    *   **Description:** Calculates the par rate for a new swap.
    *   **Request Body:** JSON with trade economics.
        ```json
        {
          "notional": 10000000,
          "term": "10Y",
          "currency": "USD",
          // ... other attributes
        }
        ```
    *   **Success Response:** `200 OK` with the calculated rate.
        ```json
        {
          "parRate": 1.5234
        }
        ```
    *   **Error Response:** `404 Not Found` if the required yield curve is not in the cache, `500 Internal Server Error` if the CAF library fails.

*   **`POST /api/valuation/calculate-risk`**:
    *   **Description:** Calculates NPV and Delta for a list of trades.
    *   **Request Body:** JSON array of trade identifiers.
    *   **Success Response:** `200 OK` with a JSON object mapping Trade IDs to their calculated values.

### 6. Dependencies

*   **In-Memory Cache (Redis):** The sole source for the yield curve data needed for calculations. The service should not talk directly to the primary database.
*   **Common Analytics Framework (CAF) DLL:** The proprietary C++ library that must be co-located and accessible from the service's file system within the container.
