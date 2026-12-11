from sample_manager import load_samples, add_sample, find_sample
def display_sample(sample):
    print("\n--- SAMPLE DETAILS ---")

    for key, value in sample.items():
        print(f"{key}: {value}")

def register_sample():
    print("\n--- REGISTER NEW SAMPLE ---")

    sample_id = input("Sample ID: ")

    existing_sample = find_sample(sample_id)

    if existing_sample:
        print("\nSample ID already exists!")
        return

    sample = {
        "sample_id": sample_id,
        "sample_name": input("Sample Name: "),
        "sample_type": input("Sample Type: "),
        "received_date": input("Received Date: "),
        "source": input("Source: "),
        "status": input("Status: "),
        "description": input("Description: ")
    }

    result = add_sample(sample)

    if result:
        print("\nSample successfully registered!")
    else:
        print("\nCould not register sample.")

def search_sample():

    print("\n--- SEARCH SAMPLE ---")

    sample_id = input("Enter Sample ID: ")

    result = find_sample(sample_id)

    if result:
        print("\nSample Found!")
        print(result)

    else:
        print("\nSample Not Found!")

def list_samples():
    samples = load_samples()

    if not samples:
        print("No samples found.")
        return

    print("\n===== ALL LABORATORY SAMPLES =====")

    for sample in samples:
        display_sample(sample)
        print("-" * 40)

def main():
    while True:
        print("\n===== LabTrack =====")
        print("1. Register New Sample")
        print("2. Search Sample")
        print("3. List All Samples")
        print("4. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            register_sample()

        elif choice == "2":
            search_sample()

        elif choice == "3":
            list_samples()

        elif choice == "4":
            print("Thank you for using LabTrack!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()

