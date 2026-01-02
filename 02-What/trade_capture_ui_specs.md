---
title: "Detailed Specification: Trade Capture UI"
version: 1.0
status: Draft
---

### 1. Overview

The Trade Capture UI is the primary web-based graphical interface for traders. It provides all necessary functionality to price, book, and view Vanilla Interest Rate Swaps. The UI must be intuitive, responsive, and provide clear feedback on system status and trade operations.

### 2. Core Components & Views

#### 2.1. Trade Input Form
This is the main form for entering the economic details of a new swap.

*   **Fields:**
    *   **Notional:** Numeric input.
    *   **Term:** Dropdown or text input (e.g., "5Y", "10Y").
    *   **Currency:** Dropdown list.
    *   **Payment Frequency:** Dropdown list.
    *   **Reset Frequency:** Dropdown list.
    *   **Day Count Convention:** Dropdown, defaulted based on currency, but overridable.
*   **Actions:**
    *   **"Price" Button:** Initiates a call to the Valuation Service to get the par rate.
    *   **"Book" Button:** Becomes active only after a successful pricing call. Initiates the trade booking workflow.
*   **Display Area:**
    *   A section to display the calculated **Par Rate** returned from the Valuation Service.

#### 2.2. Trade Blotter (Trade List View)
This view displays a list of all trades booked by the user.

*   **Columns:**
    *   Trade ID
    *   Key Economic Terms (Notional, Term, Currency, etc.)
    *   **Calculated NPV:** Net Present Value.
    *   **Calculated Delta (DV01):** The primary risk measure.
    *   Trade Status (e.g., Published, Un-published).
*   **Functionality:**
    *   Real-time updates: The blotter should automatically refresh NPV and Delta values when the system's market data state changes from "Red" to "Green".

### 3. System Status Indicator

A persistent visual indicator (e.g., a colored dot) must be displayed on all screens of the UI.

*   **Green State (Healthy):**
    *   **Meaning:** The latest EOD curves are loaded and the system is fully operational.
    *   **Functionality:** All features (pricing, booking, viewing) are enabled.
*   **Red State (Blocked):**
    *   **Meaning:** The nightly market data refresh process has failed.
    *   **Functionality:**
        *   The "Price" and "Book" buttons in the Trade Input Form must be **disabled**.
        *   A clear and prominent warning message must be displayed across the UI (e.g., "WARNING: Market data is stale. Pricing and booking are disabled.").
        *   The Trade Blotter remains viewable, but the displayed NPV and Delta values will be from the previous day.

### 4. API Interactions

The UI will communicate with the backend microservices via RESTful API calls.

*   **`POST /api/valuation/price`**:
    *   **Action:** Sent when the "Price" button is clicked.
    *   **Payload:** JSON object with the trade's economic attributes.
    *   **Response:** JSON object containing the calculated par rate.
*   **`POST /api/booking/book`**:
    *   **Action:** Sent when the "Book" button is clicked.
    *   **Payload:** JSON object with the full trade details, including the accepted rate.
    *   **Response:** Confirmation of trade submission.
*   **`GET /api/trades`**:
    *   **Action:** Fetches the list of trades for the blotter view.
    *   **Response:** JSON array of trade objects with their economic data and calculated risk values.

### 5. Performance Requirements

*   The end-to-end response time for a pricing request (from clicking "Price" to seeing the rate displayed) must be under **2 seconds**. The UI should display a loading indicator during this operation.
