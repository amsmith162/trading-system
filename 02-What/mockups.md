Here are the mockups for the OTC Derivative Booking & Risk Calculation System, reformatted for better presentation in Obsidian.

### Mockup 1: Trade Capture and Pricing Screen (Healthy State)

This is the main screen for pricing and booking a new Vanilla Interest Rate Swap.

<div style="border: 1px solid #ccc; padding: 10px; border-radius: 5px; font-family: monospace;">
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #ccc; padding-bottom: 5px; margin-bottom: 10px;">
    <span>OTC Derivative Booking & Risk System</span>
    <span style="color: green;">🟢 Healthy</span>
  </div>
  <div style="border-bottom: 1px solid #ccc; padding-bottom: 5px; margin-bottom: 10px;">
    <span style="margin-right: 10px;">File</span>
    <span style="margin-right: 10px;">Edit</span>
    <span style="margin-right: 10px;">View</span>
    <span style="margin-right: 10px;">Help</span>
  </div>
  <div>
    <h4>New Interest Rate Swap</h4>
    <p><strong>Economic Attributes:</strong></p>
    <form>
      <label for="notional">Notional:</label>
      <input type="text" id="notional" value="10,000,000" style="width: 100px;">
      <label for="currency">Currency:</label>
      <input type="text" id="currency" value="USD" style="width: 50px;">
      <br><br>
      <label for="term">Term:</label>
      <input type="text" id="term" value="10Y" style="width: 50px;">
      <label for="pay_freq">Pay Freq:</label>
      <input type="text" id="pay_freq" value="6M" style="width: 50px;">
      <label for="reset_freq">Reset Freq:</label>
      <input type="text" id="reset_freq" value="3M" style="width: 50px;">
      <br><br>
      <label for="day_count">Day Count:</label>
      <input type="text" id="day_count" value="30/360" style="width: 80px;"> (override)
    </form>
    <hr>
    <p><strong>Calculated Price:</strong></p>
    <p>Par Rate: <strong>3.125%</strong></p>
    <br>
    <button>Price</button>
    <button>Book Trade</button>
  </div>
</div>

**Scenario Notes:**

* The system is in a **Green (Healthy)** state, indicated by the green dot. All pricing and booking functions are available.
* The user has entered the minimum required attributes for a 10-year USD swap.
* After clicking "Price," the system calculated the par rate in under 2 seconds and displayed it.
* The "Book Trade" button is now active.

### Mockup 2: Trade Blotter / View Existing Trades (Healthy State)

This screen displays all the trades the user has booked.

<div style="border: 1px solid #ccc; padding: 10px; border-radius: 5px; font-family: monospace;">
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #ccc; padding-bottom: 5px; margin-bottom: 10px;">
    <span>OTC Derivative Booking & Risk System</span>
    <span style="color: green;">🟢 Healthy</span>
  </div>
  <div>
    <h4>My Trades</h4>
    <button>Refresh</button>
    <br><br>
    <table>
      <thead>
        <tr>
          <th>Trade ID</th>
          <th>Notional</th>
          <th>Ccy</th>
          <th>Term</th>
          <th>Par Rate</th>
          <th>NPV</th>
          <th>Delta (DV01)</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>1001</td>
          <td>10,000,000</td>
          <td>USD</td>
          <td>10Y</td>
          <td>3.125%</td>
          <td>+$15,000</td>
          <td>$9,870</td>
          <td>Published</td>
        </tr>
        <tr>
          <td>1002</td>
          <td>5,000,000</td>
          <td>EUR</td>
          <td>5Y</td>
          <td>2.500%</td>
          <td>-$5,200</td>
          <td>€4,500</td>
          <td>Published</td>
        </tr>
        <tr>
          <td>1003</td>
          <td>20,000,000</td>
          <td>GBP</td>
          <td>15Y</td>
          <td>4.000%</td>
          <td>+$50,100</td>
          <td>£15,600</td>
          <td>Published</td>
        </tr>
        <tr>
          <td>1004</td>
          <td>1,000,000</td>
          <td>USD</td>
          <td>2Y</td>
          <td>3.000%</td>
          <td>+$1,500</td>
          <td>$1,950</td>
          <td>Un-pub</td>
        </tr>
      </tbody>
    </table>
  </div>
</div>

**Scenario Notes:**

* The system is healthy, so the NPV and Delta values are current, based on the latest EOD curves.
* The view shows key economic terms and the primary risk figures (NPV, Delta).
* Trade 1004 has a status of "Un-published," indicating a potential delay or failure in publishing to Kafka.

### Mockup 3: Trade Capture Screen (Blocked State)

This shows the UI when the nightly data process has failed.

<div style="border: 1px solid #ccc; padding: 10px; border-radius: 5px; font-family: monospace;">
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #ccc; padding-bottom: 5px; margin-bottom: 10px;">
    <span>OTC Derivative Booking & Risk System</span>
    <span style="color: red;">🔴 Blocked</span>
  </div>
  <div>
    <h4>New Interest Rate Swap</h4>
    <div style="border: 1px solid orange; background-color: #fff3e0; padding: 10px; border-radius: 5px;">
      ⚠️ <strong>Warning:</strong> System is blocked. EOD market data is stale. Pricing is disabled.
    </div>
    <br>
    <form>
      <label for="notional">Notional:</label>
      <input type="text" id="notional" value="10,000,000" style="width: 100px;" disabled>
      <label for="currency">Currency:</label>
      <input type="text" id="currency" value="USD" style="width: 50px;" disabled>
      <br><br>
      <label for="term">Term:</label>
      <input type="text" id="term" value="10Y" style="width: 50px;" disabled>
      <label for="pay_freq">Pay Freq:</label>
      <input type="text" id="pay_freq" value="6M" style="width: 50px;" disabled>
      <label for="reset_freq">Reset Freq:</label>
      <input type="text" id="reset_freq" value="3M" style="width: 50px;" disabled>
    </form>
    <hr>
    <p><strong>Calculated Price:</strong></p>
    <p>Par Rate: <strong>---</strong></p>
    <br>
    <button disabled>Price</button>
    <button disabled>Book Trade</button>
  </div>
</div>

**Scenario Notes:**

* The system is in a **Red (Blocked)** state.
* A prominent warning message informs the user that data is stale.
* Input fields are visible, but the "Price" and "Book Trade" buttons are disabled to prevent trading on old data.

### Mockup 4: Trade Blotter / View Existing Trades (Blocked State)

This shows the trade list when the system is blocked.

<div style="border: 1px solid #ccc; padding: 10px; border-radius: 5px; font-family: monospace;">
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #ccc; padding-bottom: 5px; margin-bottom: 10px;">
    <span>OTC Derivative Booking & Risk System</span>
    <span style="color: red;">🔴 Blocked</span>
  </div>
  <div>
    <h4>My Trades</h4>
    <div style="border: 1px solid orange; background-color: #fff3e0; padding: 10px; border-radius: 5px;">
      ⚠️ <strong>Warning:</strong> EOD market data is stale. Values shown are from the previous day.
    </div>
    <br>
    <table>
      <thead>
        <tr>
          <th>Trade ID</th>
          <th>Notional</th>
          <th>Ccy</th>
          <th>Term</th>
          <th>Par Rate</th>
          <th>NPV</th>
          <th>Delta (DV01)</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>1001</td>
          <td>10,000,000</td>
          <td>USD</td>
          <td>10Y</td>
          <td>3.125%</td>
          <td style="background-color: #ffebee;">+$14,500</td>
          <td style="background-color: #ffebee;">$9,850</td>
          <td>Published</td>
        </tr>
        <tr>
          <td>1002</td>
          <td>5,000,000</td>
          <td>EUR</td>
          <td>5Y</td>
          <td>2.500%</td>
          <td style="background-color: #ffebee;">-$5,800</td>
          <td style="background-color: #ffebee;">€4,450</td>
          <td>Published</td>
        </tr>
        <tr>
          <td>1003</td>
          <td>20,000,000</td>
          <td>GBP</td>
          <td>15Y</td>
          <td>4.000%</td>
          <td style="background-color: #ffebee;">+$49,000</td>
          <td style="background-color: #ffebee;">£15,550</td>
          <td>Published</td>
        </tr>
      </tbody>
    </table>
  </div>
</div>

**Scenario Notes:**

* The system is blocked, and a warning is displayed.
* The user can still view their trades, but the NPV and Delta values are explicitly stated as being from the previous day. I've highlighted them to show they are stale.
* The "Refresh" button might be disabled, or clicking it would do nothing until the system state is healthy again. When the system returns to a Green state, this screen would auto-refresh.

### Mockup 5: Support Dashboard (Job Monitoring)

This interface is for the internal support team to monitor background processes and intervene if necessary.

<div style="border: 1px solid #ccc; padding: 10px; border-radius: 5px; font-family: monospace;">
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #ccc; padding-bottom: 5px; margin-bottom: 10px;">
    <span>System Support Dashboard</span>
    <span style="color: blue;">🛡️ Admin</span>
  </div>
  <div>
    <h4>Background Job Status</h4>
    <table style="width: 100%; border-collapse: collapse;">
      <tr style="background-color: #f0f0f0;">
        <th style="padding: 5px; text-align: left;">Job Name</th>
        <th style="padding: 5px; text-align: left;">Status</th>
        <th style="padding: 5px; text-align: left;">Last Run</th>
        <th style="padding: 5px; text-align: left;">Details</th>
      </tr>
      <tr>
        <td style="padding: 5px;">MDX Data Fetch</td>
        <td style="padding: 5px; color: green;"><strong>Success</strong></td>
        <td style="padding: 5px;">2025-10-04 18:30:00</td>
        <td style="padding: 5px;">Fetched 45 curves.</td>
      </tr>
      <tr>
        <td style="padding: 5px;"><strong>Cache Refresh</strong></td>
        <td style="padding: 5px; color: red;"><strong>Failed</strong></td>
        <td style="padding: 5px;">2025-10-04 18:30:05</td>
        <td style="padding: 5px; color: red;">Redis Connection Timeout</td>
      </tr>
      <tr>
        <td style="padding: 5px;">Trade Publisher</td>
        <td style="padding: 5px; color: green;">Success</td>
        <td style="padding: 5px;">2025-10-04 18:35:00</td>
        <td style="padding: 5px;">0 Pending Trades</td>
      </tr>
    </table>
    <br>
    <div style="border: 1px solid #ddd; padding: 10px; border-radius: 5px; background-color: #fafafa;">
      <h5>Actions</h5>
      <p>Use strictly for recovery of Red State.</p>
      <button style="background-color: #d9534f; color: white; border: none; padding: 8px 15px; border-radius: 3px; cursor: pointer;">⚡ Re-trigger Cache Refresh</button>
    </div>
  </div>
</div>

**Scenario Notes:**

* This view highlights the root cause of a "Red State" (the Cache Refresh job failed).
* The **"Re-trigger Cache Refresh"** button is the primary manual control to attempt recovery.
