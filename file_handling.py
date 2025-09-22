# Writing to a file
# with open('example.txt', 'w') as file:
#     file.write("Hello, VS Code!\n")
#     file.write("This is a sample file handling program.\n")

# print("Data written to 'example.txt'.")
# Reading from the file
# with open('harsh_top.txt', 'r') as harsh_top:
#     content = harsh_top.read()
#     print("File content:\n", content)
def register_user():
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    with open("users.txt", "a") as file:
        file.write(f"{username},{password}\n")
    print("User registered successfully.")

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    with open("users.txt", "r") as file:
        users = file.readlines()
        for user in users:
            user_info = user.strip().split(",")
            if user_info[0] == username and user_info[1] == password:
                print("Login successful!")
                return
        print("Invalid credentials.")

# Main program
while True:
    choice = input("1. Register\n2. Login\n3. Exit\nEnter your choice: ")
    if choice == "1":
        register_user()
    elif choice == "2":
        login()
    elif choice == "3":
        break
