from app.flow_engine import execute_flow
import json

def test_flow():
    with open("flow.json") as f:
        data = json.load(f)

    result = execute_flow(data)
    assert result["status"] == "completed"
    assert "processed" in result["final_context"]
