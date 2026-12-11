from sample_manager import load_samples, add_sample, find_sample

def search_sample():

    print("\n--- SEARCH SAMPLE ---")

    sample_id = input("Enter Sample ID: ")

    result = find_sample(sample_id)

    if result:
        print("\nSample Found!")
        print(result)

    else:
        print("\nSample Not Found!")

def main():

    print("===== LABTRACK =====")

    samples = load_samples()

    print(f"Existing samples: {len(samples)}")

    sample = {
        "sample_id": input("Sample ID: "),
        "sample_name": input("Sample name: "),
        "sample_type": input("Sample type: "),
        "received_date": input("Received date: "),
        "source": input("Source: "),
        "status": "Received",
        "description": input("Description: ")
    }

    add_sample(sample)


if __name__ == "__main__":
    search_sample()