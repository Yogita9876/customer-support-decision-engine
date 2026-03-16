import json

def load_customer(customer_id):

    with open("data/customer_history.json") as f:
        data = json.load(f)

    return data.get(customer_id)
