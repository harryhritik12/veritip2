import uvicorn
from veritip.api.routes import app
from veritip.store.db import init_db

if __name__ == "__main__":
    # Initialize the database and create tables
    init_db()
    
    print("======================================================================")
    print("🛡️ Veritip - Pump-and-Dump Immune System Initialized Successfully!")
    print("FastAPI Swagger Docs:  http://127.0.0.1:8000/docs")
    print("Broker Widget Demo:    http://127.0.0.1:8000/widget")
    print("======================================================================")
    
    uvicorn.run("veritip.api.routes:app", host="127.0.0.1", port=8000, reload=False)
