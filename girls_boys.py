# welcome to coding duniya!
import random
user = input("Enter ur choice, 1 - Boy 2 - Girl")
options = ["Girl", "boy"]
computer_choice = random.choice(options)
if user == computer_choice:
    print("u wanna ")
else:
    print(" u not wanna a thing u want")