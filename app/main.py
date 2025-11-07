from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.flow_engine import execute_flow

app = FastAPI(title="Flow Manager Service")

class FlowRequest(BaseModel):
    flow: dict

@app.post("/run-flow")
def run_flow(request: FlowRequest):
    try:
        return execute_flow(request.dict())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
