# Flow Manager Microservice

### Run Locally
pip install -r requirements.txt
uvicorn app.main:app --reload

### Run Tests
pytest

### Run with Docker
docker build -t flow-manager .
docker run -p 8000:8000 flow-manager

### API Call
curl -X POST http://localhost:8000/run-flow -H "Content-Type: application/json" -d @flow.json
# management_portal
# management_portal
