import random

def analyze_complaint(prompt):

    # Extract complaint part from prompt
    if "Complaint:" in prompt:
        complaint = prompt.split("Complaint:")[-1].lower()
    else:
        complaint = prompt.lower()

    if "broken" in complaint or "damaged" in complaint:
        return {
            "sentiment": "Negative",
            "complaint_type": "Damaged Product",
            "recommended_action": "refund",
            "confidence": round(random.uniform(0.88,0.96),2),
            "churn_risk": "High"
        }

    elif "late" in complaint or "delay" in complaint:
        return {
            "sentiment": "Negative",
            "complaint_type": "Delivery Delay",
            "recommended_action": "retention",
            "confidence": round(random.uniform(0.82,0.91),2),
            "churn_risk": "Medium"
        }

    elif "manager" in complaint or "supervisor" in complaint:
        return {
            "sentiment": "Very Negative",
            "complaint_type": "Escalation Request",
            "recommended_action": "escalate",
            "confidence": round(random.uniform(0.90,0.97),2),
            "churn_risk": "High"
        }

    else:
        return {
            "sentiment": "Neutral",
            "complaint_type": "General Complaint",
            "recommended_action": "escalate",
            "confidence": round(random.uniform(0.70,0.80),2),
            "churn_risk": "Low"
        }