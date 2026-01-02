Write-Host "Starting OTC Trading System Services..." -ForegroundColor Green

# 1. Start Valuation Service (Port 8001)
Write-Host "Starting Valuation Service on Port 8001..."
Start-Process -FilePath "venv\Scripts\python.exe" -ArgumentList "-m uvicorn src.2-Services.valuation_service.main:app --host 127.0.0.1 --port 8001 --reload" -NoNewWindow
# Simple wait to stagger starts
Start-Sleep -Seconds 2

# 2. Start Trade Booking Service (Port 8002)
Write-Host "Starting Trade Booking Service on Port 8002..."
Start-Process -FilePath "venv\Scripts\python.exe" -ArgumentList "-m uvicorn src.2-Services.trade_booking_service.main:app --host 127.0.0.1 --port 8002 --reload" -NoNewWindow
Start-Sleep -Seconds 2

# 3. Start Frontend (Port 5173)
Write-Host "Starting Frontend on Port 5173..."
Set-Location "src\1-Presentation\trade-capture-ui"
Start-Process -FilePath "cmd.exe" -ArgumentList "/c npm run dev" -NoNewWindow

Write-Host "All services started." -ForegroundColor Green
Write-Host "Frontend: http://localhost:5173"
Write-Host "Valuation API: http://localhost:8001/docs"
Write-Host "Booking API: http://localhost:8002/docs"
