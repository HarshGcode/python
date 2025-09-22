# def fibonacci(n):
#     if(n<2):
#         return 1
#     return (fibonacci(n-1)+fibonacci(n-2))
# n = int(input("enter the number of terms"))
# for i in range(n):
#     print(fibonacci(i))
# def account_generator(first_name, last_name):
#     account_name = first_name[:3] + last_name[:3]  # Concatenate the first 3 characters
#     return account_name

# # List of names (first name and last name pairs)
# names = [
#     ("Harsh", "Gupta"),
#     ("Julie", "Blevins"),
#     ("Alice", "Johnson"),
#     ("Michael", "Smith"),
# ]

# # Generating account names for each name in the list
# for first_name, last_name in names:
#     new_account = account_generator(first_name, last_name)
#     print(f"Generated account name for {first_name} {last_name}: {new_account}")
# first = "harsh"
# last_name = "gupta"
# def name (n):
#     var = first[-4:]+last_name[-5:]
#     return var
# nnme = name(first + last_name)
# print(nnme)

# def strin(string1,string2):
    # common = []
    # for letter in string1:
    #     if (letter in string2) :
    #         common.append(letter)
    # return common
# print(strin("harsh","abhishek"))
def con(string1,string2):
    common = []
    for letter in string1:
        if (letter in string2) and not (letter in common):
            common.append(letter)
    return common
print(con("harsh","isha"))

    