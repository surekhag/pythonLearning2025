# PowerShell script to run all three FastAPI microservices in new windows
Start-Process powershell -ArgumentList 'cd user_service; uvicorn main:app --reload --port 8001'
Start-Process powershell -ArgumentList 'cd product_service; uvicorn main:app --reload --port 8002'
Start-Process powershell -ArgumentList 'cd order_service; uvicorn main:app --reload --port 8003'
