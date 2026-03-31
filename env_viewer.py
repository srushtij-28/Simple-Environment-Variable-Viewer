import os

choice = input("1. View all variables\n2. Get specific variable\nChoose option: ")

if choice == "1":
    print("\nEnvironment Variables:\n")
    for key, value in os.environ.items():
        print(f"{key}: {value}")

elif choice == "2":
    var = input("Enter variable name: ")
    value = os.environ.get(var)

    if value:
        print(f"\n{var}: {value}")
    else:
        print("Variable not found")

else:
    print("Invalid choice")
