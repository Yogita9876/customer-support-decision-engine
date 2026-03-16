import json

def load_transcripts():

    with open("data/transcripts.json") as f:
        return json.load(f)