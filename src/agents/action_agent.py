import random

def run_agent(action):

    case_id = "CASE-" + str(random.randint(1000,9999))

    if action == "refund":
        return {
            "agent": "Refund Agent",
            "message": "Refund case created and sent for review.",
            "case_id": case_id
        }

    if action == "retention":
        coupon = "SAVE" + str(random.randint(10,40))

        return {
            "agent": "Retention Agent",
            "message": f"Generated retention offer with coupon {coupon}",
            "case_id": case_id
        }

    if action == "escalate":
        return {
            "agent": "Escalation Agent",
            "message": "Supervisor notified for manual review.",
            "case_id": case_id
        }
