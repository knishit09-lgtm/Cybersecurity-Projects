# Caesar Cipher Encryption Tool

print("=== Caesar Cipher Encryption Tool ===")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

encrypted = ""

# Encrypt each character
for char in message:

    # Encrypt uppercase letters
    if char.isupper():
        encrypted += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))

    # Encrypt lowercase letters
    elif char.islower():
        encrypted += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))

    # Keep spaces and symbols unchanged
    else:
        encrypted += char

print("\nOriginal Message :", message)
print("Encrypted Message:", encrypted)