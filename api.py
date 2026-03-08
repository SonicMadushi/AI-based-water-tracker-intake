from fastapi import FastAPI
from pydantic import BaseModel
from src.agent import WaterIntakeAgent
from src.database import log_intake, get_intake_history
from src.logger import log_message

# This 'app' is what uvicorn src.api:app looks for
app = FastAPI()
agent = WaterIntakeAgent()

class WaterIntakeRequest(BaseModel):
    user_id: str  
    intake_ml: int

# ADD THIS: This stops the 404 error when you visit http://127.0.0.1:8000
@app.get("/")
async def home():
    return {"message": "Water Tracker API is running!", "docs": "/docs"}

@app.post("/log_intake")
async def log_water_intake(request: WaterIntakeRequest):
    log_message(f"Logging {request.intake_ml}ml for {request.user_id}")
    
    # AI Analysis
    analysis = agent.analyze_intake(request.intake_ml)
    
    # Save to SQLite
    log_intake(request.user_id, request.intake_ml)
    
    return {
        "message": "Success",
        "ai_analysis": analysis
    }

@app.get("/intake_history/{user_id}")
async def intake_history(user_id: str):
    history = get_intake_history(user_id)
    return {"user_id": user_id, "history": history}