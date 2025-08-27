from fastapi import FastAPI, Depends
from supabase import create_client, Client
from typing import List, Dict, Any
import uvicorn

app2 = FastAPI()

# Database connection
SUPABASE_URL = "https://fuhjbiswukesrolmbvop.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImZ1aGpiaXN3dWtlc3JvbG1idm9wIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc1NTg2NjcwMywiZXhwIjoyMDcxNDQyNzAzfQ.hfImxE5gvZMyX3drrLLPeG5rmJXIZc7GBRSOFKqrghE"

def get_db() -> Client:
    return create_client(SUPABASE_URL, SUPABASE_KEY)

# Parking slots table
@app2.get("/api/parking_slots", response_model=List[Dict[str, Any]])
def get_parking_slots(db: Client = Depends(get_db)):
    result = db.table("parking_slots").select("*").execute()
    return result.data

# Current parking slots table
@app2.get("/api/parking_slots_current", response_model=List[Dict[str, Any]])
def get_parking_slots_current(db: Client = Depends(get_db)):
    result = db.table("parking_slots_current").select("*").execute()
    return result.data

# System overview table
@app2.get("/api/system_overview", response_model=List[Dict[str, Any]])
def get_system_overview(db: Client = Depends(get_db)):
    result = db.table("system_overview").select("*").execute()
    return result.data

# System status table
@app2.get("/api/system_status", response_model=List[Dict[str, Any]])
def get_system_status(db: Client = Depends(get_db)):
    result = db.table("system_status").select("*").execute()
    return result.data


# Gate status table
@app2.get("/api/gate_status", response_model=List[Dict[str, Any]])
def get_gate_status(db: Client = Depends(get_db)):
    result = db.table("gate_status").select("*").execute()
    return result.data

# Current gate status table
@app2.get("/api/gate_status_current", response_model=List[Dict[str, Any]])
def get_gate_status_current(db: Client = Depends(get_db)):
    result = db.table("gate_status_current").select("*").execute()
    return result.data

# Environment table
@app2.get("/api/environment", response_model=List[Dict[str, Any]])
def get_environment(db: Client = Depends(get_db)):
    result = db.table("environment").select("*").execute()
    return result.data

# Run the app
if __name__ == "__main__":
    uvicorn.run("supa:app2", host="127.0.0.1", port=8000, reload=True)
