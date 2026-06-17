print("=== Password Generator ===")

# User input for password length
length = int(input("Enter password length: "))

# User choice for complexity
print("Choose complexity:")
print("1. Letters only")
print("2. Letters + Numbers")
print("3. Letters + Numbers + Special Characters")

choice = input("Enter choice (1/2/3): ")

# Define character sets
letters = string.ascii_letters
numbers = string.digits
special = string.punctuation

# Select characters based on user choice
if choice == '1':
    characters = letters
elif choice == '2':
    characters = letters + numbers
elif choice == '3':
    characters = letters + numbers + special
else:
    print("Invalid choice, using default (letters only)")
    characters = letters

# Generate password
password = ''.join(random.choice(characters) for i in range(length))

# Display result
print("Generated Password:", password)
