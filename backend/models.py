from pydantic import BaseModel, validator
from datetime import datetime

class SignalInput(BaseModel):
    id: str
    symbol: str
    action: str
    price: float
    timestamp: str

    @validator('action')
    def action_must_be_buy_or_sell(cls, v):
        if v not in ['BUY', 'SELL']:
            raise ValueError('action must be BUY or SELL')
        return v

    @validator('price')
    def price_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('price must be greater than 0')
        return v

    @validator('timestamp')
    def timestamp_must_be_valid(cls, v):
        try:
            datetime.fromisoformat(v.replace('Z', '+00:00'))
        except:
            raise ValueError('timestamp must be valid ISO8601 format (e.g., 2026-05-29T12:00:00Z)')
        return v