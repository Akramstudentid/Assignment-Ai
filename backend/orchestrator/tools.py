import random

def order_lookup(order_id):
    if random.random() < 0.2:
        return {"status": "failed", "error": "Service down"}

    return {
        "status": "success",
        "data": f"Order {order_id} is delivered tomorrow."
    }
