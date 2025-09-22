# learn function
# def addition(a,b):
#     return a+b
# print(addition(4,10))
# print(addition(5,10))
# print(addition(4,100000))

# def substraction(a,b):
#     return a-b
# print(substraction(60,50))
#sum of sample list
# def sum_of_list():
#     sample_list = [8, 2, 3, 0, 7]
#     total = sum(sample_list)  # Calculate the sum of the entire list
#     print(total)

# sum_of_list()
# Define a function named 'multiply' that takes a list of numbers as input
# 
#reverse the string
def reverse_string(str1):
    rstr1 = " "
    index = len(str1)
    while index >0:
        rstr1 += str1[index-1]
        index = index - 1
    return rstr1
print(reverse_string("1234abcd"))

    
