# user = int(input("ENTER THE AMOUNT > 10000  :"))
# dress = int(input("Enter the value of ur dress > 5000  :"))
# # U GET 50% DISCOUNT IF CONDITION IS FULLFILL
# if (user == 10000) and (dress >= 5000):
#     result = user/2
# elif user == 5000 :
#     print(" u get only 5000 onlu cloth")
# print(result)
var_1 = int(input("Enter the value"))
var_2 = int(input("Enter the value"))
#operation
operation = input("Enter the operation +,-,*")
if operation == '+':
    result= var_1 + var_2
elif operation == '-':
    result = var_1 - var_2
elif operation == '*':
    result = var_1*var_2
print(result)
