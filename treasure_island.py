print("Welcome to treasure island")
print("Your mission is to find the treasure")
choice_1 = input('You have two option"Left"or "Right"').lower()
if choice_1 == 'right':
    choice_2 = input("You\'ve come to lake.""There is an island in the middle of the lake,""Type ""wait""type of ""swim""").lower()
    if choice_2 == 'wait':
        choice_3 = input("which color do u like we have only three color in display' red' or'yellow'or 'blue'").lower()
        if choice_3 == 'red':
            print('game is over now')
        elif choice_3 == 'yellow':
            print('Now u win the win ')
        elif choice_3 == 'blue':
            print('game is over now')
        else:
            print("invalid color u choose")
    elif choice_2== 'swim':
        print('game is over')
elif choice_1 == 'left':
    print('game is over')