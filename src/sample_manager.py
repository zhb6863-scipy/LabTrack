import json
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "samples.json"


def load_samples():
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_samples(samples):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(samples, file, indent=4)


def add_sample(sample):
    samples = load_samples()

    for item in samples:
        if item["sample_id"] == sample["sample_id"]:
            print("Error: This Sample ID already exists!")
            return False

    samples.append(sample)
    save_samples(samples)

    print("Sample successfully registered!")
    return True
def find_sample(sample_id):

    samples = load_samples()

    for item in samples:
        if item["sample_id"] == sample_id:
            return item

    return None