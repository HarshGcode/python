# welcome message
print("Welcome to the simple calculator")
#Taking input from the user and convert in to float
num_1 = float(input("Enter the value   :"))
num_2 = float(input("Enter the value   :"))

# asking the user for the operation
operation = input("Enter the operation(+,-,*,/,//):")# that because its string operation == string
if operation == '+':
    result= num_1 + num_2
elif operation == '-':
    result = num_1 - num_2
elif operation == '*':
    result = num_1*num_2
elif operation == '/':
    result = num_1/num_2
elif operation == '//':
    result= num_1//num_2
else:
    print("invalid operator")
print("the result is  :",result)