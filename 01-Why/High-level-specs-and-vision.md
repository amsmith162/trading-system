---
title: High-Level Product Vision: OTC Derivative Booking & Risk Calculation System
status: Draft
date: 
version: 0.1
---

Of course. Based on our detailed interaction, here is a high-level specification for the OTC Derivative Booking & Risk Calculation System MVP.

***

### **High-Level Specification: OTC Derivative Booking & Risk System (MVP)**

This document outlines the high-level design and core functionality for the Minimum Viable Product (MVP) of the system, focusing on Vanilla Interest Rate Swaps. It is based on the objectives defined in the Vision Document and the specific requirements gathered.

#### **1. MVP Scope & Objectives**

*   **Product Focus:** Vanilla Interest Rate Swaps (IRS) only.
*   **Primary Goal:** Provide traders with a single, unified platform to price, book, and view their Vanilla IRS trades, replacing the current fragmented or manual process.
*   **Valuation Model:** All valuation and risk calculations will be based on End-of-Day (EOD) yield curves. There is no intra-day pricing requirement for the MVP.
*   **Core Metrics:** The system will calculate and display Net Present Value (NPV) and Delta (DV01/PV01) as the primary risk measures.

#### **2. System Architecture Overview**

The system will be built on a microservices architecture. The key components and data flows are as follows:

1.  **Trade Capture UI:** A web-based front-end where traders input and view trade data.
2.  **Trade Booking Service:** A microservice responsible for handling the business logic of booking, saving, and publishing trades.
3.  **Valuation Service:** A dedicated microservice that wraps the bank's proprietary C++ pricing library (CAF) to perform all NPV and risk calculations.
4.  **Data Persistence:**
    *   **Primary Database (Relational - SQL Server/Postgres):** The official source of truth for all trade data and the master repository for EOD yield curves.
    *   **In-Memory Cache (Redis):** Stores the current day's EOD yield curves to ensure high-speed retrieval for pricing and meet the sub-2-second performance target.
5.  **External Systems:**
    *   **MDX (Market Data System):** The upstream source for all EOD yield curves, accessed via a REST API.
    *   **Kafka:** The message broker used to publish booked trades for downstream consumption by the bank-wide trade repository and confirmation systems.

#### **3. Core User Workflows**

**3.1. Workflow 1: Pricing & Booking a New Swap**

1.  **Trade Input:** The trader enters the minimum economic attributes for a Vanilla IRS: Notional, Term, Currency, Payment & Reset Frequencies. All other conventions (e.g., day count) will be defaulted based on currency but can be overridden.
2.  **Pricing Request:** The trader requests a price.
3.  **Calculation:**
    *   The UI calls the **Valuation Service**.
    *   The Valuation Service retrieves the appropriate EOD yield curve from the **Redis Cache**.
    *   It passes the trade details and curve data to the **Common Analytics Framework (CAF) DLL**.
    *   CAF calculates the par rate for the fixed leg of the swap (the "price").
4.  **Price Display:** The par rate is returned and displayed to the trader. The entire process must complete within **1-2 seconds**.
5.  **Booking:** The trader accepts the rate and clicks "Book."
6.  **Post-Booking Process:**
    *   The **Trade Booking Service** saves the trade to the primary **Database** with a status of "Un-published."
    *   The service then serializes the trade data into the agreed-upon JSON schema.
    *   The JSON message is published to a designated **Kafka topic**.
    *   If the Kafka publish fails, the trade remains "Un-published" and will be retried.
    *   Upon a successful publish, the trade's status is updated to "Published."

**3.2. Workflow 2: Viewing Existing Trades**

1.  **Trade List:** The trader navigates to their trade list view (blotter).
2.  **Data Display:** The system displays the list of all booked trades, showing key economic terms along with the two most important calculated values: **NPV** and **Delta (DV01)**.
3.  **Calculation:** These values are calculated by the **Valuation Service** using the current EOD curves stored in the **Redis Cache**.

#### **4. System States & Failure Handling**

The system's operational integrity is paramount. A simple visual indicator (e.g., a colored dot) will be present on all UI screens.

*   **Green State (Healthy):** Indicates that the latest EOD curves have been successfully fetched from MDX, stored in the database, and loaded into the Redis cache. The system is fully operational.
    *   **Auto-Update:** When the system transitions from Red to Green, any open trade list views will **automatically refresh** to display the correct NPV and Delta values calculated with the new curves.
*   **Red State (Blocked):** Indicates a failure in the nightly data process (e.g., the cache refresh job failed).
    *   **Pricing & Booking:** All functionality for pricing new trades and booking is **completely disabled**. Users will be blocked to prevent decisions based on stale data.
    *   **Viewing Existing Trades:** Traders **can** still view their list of existing trades. The NPV and Delta values shown will be the last successfully calculated figures (i.e., from the previous day's data). A clear and prominent warning will be displayed indicating that the data is not current.

#### **5. Technical & Architectural Constraints**

*   **Valuation Service Host:** The **Common Analytics Framework (CAF)** is a C++ DLL. To ensure compatibility, the Valuation Service will be a **C# microservice hosted in a Windows container**.
*   **Performance:** The end-to-end response time for a pricing request must be under **2 seconds**.
*   **Monitoring:** A dedicated Support Dashboard must be created to monitor the status of background jobs, including:
    *   MDX data fetch success/failure.
    *   Cache refresh success/failure.
    *   EOD trade publishing success/failure.
*   **Manual Intervention:** The support team must have the ability to manually re-trigger the cache refresh job via a control on the monitoring dashboard.

***