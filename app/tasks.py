def task1_fetch_data():
    data = {"values": [10, 20, 30]}
    return "success", data


def task2_process_data(data):
    processed = [x * 2 for x in data["values"]]
    return "success", {"processed": processed}


def task3_store_data(data):
    print("Stored data:", data["processed"])
    return "success", {"stored": True}


TASK_REGISTRY = {
    "task1": task1_fetch_data,
    "task2": task2_process_data,
    "task3": task3_store_data
}
