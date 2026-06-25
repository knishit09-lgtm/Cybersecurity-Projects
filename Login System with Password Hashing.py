# Login System with Password Hashing

import hashlib

print("=== Secure Login System ===")

# Create username and password
username = input("Create Username: ")
password = input("Create Password: ")

# Convert password into SHA-256 hash
hashed_password = hashlib.sha256(password.encode()).hexdigest()

print("\nAccount Created Successfully!")

# Login section
print("\n=== Login ===")

login_username = input("Enter Username: ")
login_password = input("Enter Password: ")

# Hash the entered password
login_hash = hashlib.sha256(login_password.encode()).hexdigest()

# Verify credentials
if login_username == username and login_hash == hashed_password:
    print("\nLogin Successful!")
else:
    print("\nInvalid Username or Password!")