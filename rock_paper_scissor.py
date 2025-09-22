# import random
# print('welcome to rock, paper, scissor game')
# print('Rules:')
# #list of option
# options = ['Rock','paper','scissor']
# user = input("Enter your random 1 - rock,2 - paper,3-scissor")
# computer_choice = random.choice(options)
# list = [1,2,3,4,5]
# user = int(input("enter the value"))
# computer_choice = random.choice(list)
# if computer_choice == user:
#     print("in range")
# else:
#     print("out of range")
# character = ['man','women','child']
# s = random.choice(character)
# setting = ['have ego','have attitude','have naughty']
# i = random.choice(setting)
# action = ['active','quick','slow']
# y = random.choice(action)
# grp = [s + '  ' + i+'   '+y]
# print(grp)ṇṇ
import random

# Welcome message
print("Welcome, guys! Now we are playing the Rock, Paper, Scissors game.")

# List of available options
options = ['Rock', 'Paper', 'Scissor']

# User input
user = input("Enter your choice (Rock, Paper, Scissor): ").capitalize()

# Computer randomly chooses from the options
computer_choice = random.choice(options)

# Display both choices
print(f"You chose: {user}")
print(f"Computer chose: {computer_choice}")

# Game logic
if user == computer_choice:
    print("It's a tie!")
elif (user == 'Rock' and computer_choice == 'Scissor') or \
     (user == 'Paper' and computer_choice == 'Rock') or \
     (user == 'Scissor' and computer_choice == 'Paper'):
    print("You win!")
else:
    print("You lose!")

# Explanation of result
if (computer_choice == 'Rock' and user == 'Paper'):
    print("Paper beats Rock.")
elif (computer_choice == 'Paper' and user == 'Scissor'):
    print("Scissor beats Paper.")
elif (computer_choice == 'Scissor' and user == 'Rock'):
    print("Rock beats Scissor.")
    
