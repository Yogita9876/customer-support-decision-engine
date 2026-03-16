def show_pipeline(stage):

    pipeline = [
        "API Gateway – Request received",
        "Lambda – Complaint stored",
        "DynamoDB – Customer history retrieved",
        #"Comprehend – NLP analysis completed",
        "Bedrock – AI decision generated",
        "Step Functions – Workflow executed",
        "Agent – Action triggered"
    ]

    output = []

    for i, step in enumerate(pipeline):

        if i <= stage:
            output.append(f"✔ {step}")
        else:
            output.append(f"⬜ {step}")

    return output
