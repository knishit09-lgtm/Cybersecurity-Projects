
import hashlib

# Display program title
print("=== File Integrity Checker ===")


filename = "sample.txt"

try:
    # Open the file in binary read mode ("rb")
    # Binary mode is required for hashing files correctly
    with open(filename, "rb") as file:

        # Read all contents of the file
        data = file.read()

    # Generate a SHA-256 hash of the file contents
    hash_value = hashlib.sha256(data).hexdigest()

    # Display the results
    print("\nFile Analysis")
    print("-------------------")
    print("File Name:", filename)

    # Display the generated hash
    print("SHA-256 Hash:")
    print(hash_value)

# Handle the case where the file does not exist
except FileNotFoundError:
    print("File not found.")