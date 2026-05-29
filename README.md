# Signal Ingestion Dashboard

A trading signal ingestion system that accepts webhook signals, validates them, prevents duplicates, and displays them in a React dashboard.

## Tech Stack

- Backend: Python + FastAPI
- Database: SQLite
- Frontend: React
- Ports: Backend on 8000, Frontend on 3000

## How to Run Locally

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm (comes with Node.js)

### Backend Setup

1. Open terminal and navigate to backend folder:
cd backend


2. Create virtual environment:

Windows:
python -m venv venv
venv\Scripts\activate

Mac/Linux:
python3 -m venv venv
source venv/bin/activate


3. Install dependencies:
pip install fastapi uvicorn


4. Start the backend server:
uvicorn main:app --reload --port 8000

Keep this terminal running.



### Frontend Setup

1. Open a new terminal and navigate to frontend folder:
cd frontend

2. Install dependencies:
npm install

3. Start React app:
npm start


Browser opens to http://localhost:3000

### Testing the Application

Once both servers are running:

1. Submit a valid signal:
   - ID: sig001
   - Symbol: AAPL
   - Action: BUY
   - Price: 182.40
   - Timestamp: 2026-05-29T10:00:00Z

2. View the signal in the table

3. Test duplicate: Submit same signal again - it is ignored

4. Test validation: Try negative price or wrong action

5. Filter signals: Type AAPL in the filter box

## API Endpoints

### POST /signals

Request body:
{
  "id": "abc123",
  "symbol": "AAPL",
  "action": "BUY",
  "price": 182.4,
  "timestamp": "2026-05-29T10:00:00Z"
}

Validation rules:
- All fields required
- Action must be BUY or SELL
- Price must be greater than 0
- Timestamp must be valid ISO8601 format

### GET /signals

Query parameters:
- symbol (optional) - Filter by symbol

## Features Implemented

### Backend
- Full input validation with clear error messages
- Duplicate detection by ID within 24 hours
- SQLite persistence
- CORS configured for React
- Filtering by symbol

### Frontend
- Form with all required fields
- Real-time validation error display
- Loading states
- Empty state when no signals
- Filter input updates table in real-time
- Table sorted by timestamp newest first
- Color coding: BUY green, SELL red

## What I Would Improve With More Time

1. Add authentication with API keys
2. Add pagination for large datasets
3. Add WebSocket for real-time updates
4. Write unit tests
5. Move from SQLite to PostgreSQL
6. Dockerize both backend and frontend
7. Add structured logging
8. Add metrics tracking
9. Add bulk endpoint for multiple signals
10. Add retry logic for database failures

## Assumptions Made

1. Timestamp format is ISO8601 strings
2. Duplicate window uses server received_at time
3. Duplicate signals silently ignored
4. Price must be positive with no upper limit
5. Symbol filter is case-insensitive
6. 24-hour window is exact from server receipt
7. Newest signals appear first
8. SQLite is sufficient for this scale

## Troubleshooting

Backend won't start:
- Check if port 8000 is in use
- Make sure virtual environment is activated
- Verify dependencies are installed

Frontend can't connect:
- Confirm backend is running on port 8000
- Check for CORS errors in browser console

Form validation errors:
- Timestamp must be ISO8601: YYYY-MM-DDTHH:MM:SSZ
- Price must be a positive number
- Action must be exactly BUY or SELL

## Bonus Question

If signals arrived at thousands per second, the first thing I would change is to implement a message queue (RabbitMQ or Redis Streams) between the HTTP endpoint and database. The HTTP endpoint would quickly acknowledge receipt and push signals to the queue, while a separate worker process would handle validation, deduplication using Redis with 24-hour TTL, and batch writes to the database. This prevents the database from becoming a bottleneck and allows the system to handle traffic spikes gracefully.