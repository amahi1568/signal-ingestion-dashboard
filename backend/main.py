from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from database import init_db, is_duplicate, save_signal, get_all_signals
from models import SignalInput

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    init_db()

@app.post("/signals")
def create_signal(signal: SignalInput):
    if is_duplicate(signal.id):
        return {"message": "duplicate signal ignored (received within 24 hours)"}
    
    save_signal(signal.dict())
    return {"message": "signal accepted", "signal": signal.dict()}

@app.get("/signals")
def list_signals(symbol: str = None):
    signals = get_all_signals(symbol)
    return signals