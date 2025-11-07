from app.tasks import TASK_REGISTRY

def execute_flow(flow_json: dict):
    flow = flow_json["flow"]
    current_task = flow["start_task"]
    context = {}

    condition_map = {c["source_task"]: c for c in flow["conditions"]}

    while current_task != "end":
        task_func = TASK_REGISTRY.get(current_task)
        if not task_func:
            raise Exception(f"Task {current_task} not found")

        status, result = task_func() if not context else task_func(context)

        if result:
            context.update(result)

        condition = condition_map.get(current_task)
        if not condition:
            break

        current_task = (
            condition["target_task_success"]
            if status == condition["outcome"]
            else condition["target_task_failure"]
        )

    return {"status": "completed", "final_context": context}
