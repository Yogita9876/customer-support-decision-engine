import json

FILE = "data/analytics.json"


def load_analytics():

    with open(FILE) as f:
        return json.load(f)


def update_analytics(action):

    data = load_analytics()

    data["total_calls"] += 1

    if action == "refund":
        data["refunds"] += 1

    elif action == "retention":
        data["retention"] += 1

    elif action == "escalate":
        data["escalations"] += 1

    with open(FILE, "w") as f:
        json.dump(data, f)

    return data