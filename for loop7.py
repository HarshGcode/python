# for i in range(0,9,-1):
#     print(i)

# ingredients = ["milk", "sugar", "vanilla extract", "dough", "chocolate"]
# length = len(ingredients)
# index = 0
# while index < length:
#   print(ingredients[index])
#   index += 1
# my_favorite_numbers = [4, 8, 15, 16, 42]

# for number in my_favorite_numbers:

 
#   print(number)

# for i in range(1,11):
#   if i == 4:
#     break
#   print(i*2)
# 
#nested loop
#make a list

    
# list1=[1,2,3,4,5,6,7,100]
# list2=100
# for i in list1:
#   print(i)
#   for j in list1:
#     list2 += j
#     print(list2)
# #list comprenshive
# numbers = [1,2,3,4,5,89]
# numbersss = [i*89 for i in numbers]

# print(numbersss)
#list comprenshive me and my siblings 
# birth = [1,5,9,10]
# births = [i*3 for i in birth]
# print(births)  
#list comprenshive
# desired_list = []
# for i in range(5):
#     desired_list.append(i -1)

# print(desired_list)
# #[i-1 for i in range(5)]
# def multiply_list_by_two(numbers):
#     retuSunrn [num*2 for num in numbers]
               

# # Example usage:
# numbers = [1, 2, 3, 4, 5]
# result = multiply_list_by_two(numbers)
# print("The multiples of 2 are:", result)
# def multiple_of_three(numbers):
#     return [num*3 for num in numbers]
# numbers = [1,2,3,4,5]
# result=multiple_of_three(numbers)
# print("the multiple of three",result)
# days = ["monday","tuesday","wednesday","thursday","friday","saturday"]#variable assign
# def week_days(day_wise):#function define
#     today = day_wise[1]#which days
#     yesterday = day_wise[0]
#     tomorrow = day_wise[2]
#     return today,yesterday,tomorrow
# sunny,cloudly,thail=  week_days(days)
# print(sunny)
# print(cloudly)
# print(thail)
#function
#tourist places vist
# India = ['uk','germany','france','paris']
# def India_tour(India_data):
#     first = India[0]
#     second = India[1]
#     Third= India[2]
#     return first,second,Third
# sunday,monday,tuesday=India_tour(India)
# print(sunday)
# print(monday)
# print(tuesday)
#dating
# dating = ['riya','priya','shurbhi','bhommi','aiyushi','sakshi','yashi','preeti']
# def my_first_date(dating_n):
#     first = dating[0]
#     second = dating[1]
#     third = dating[2]
#     fourth = dating[3]
#     fifth = dating[4]
#     sixth = dating[5]
#     seventh = dating[6]
#     eighth = dating[7]
#     return first,second,third,fourth,fifth,sixth,seventh
# sunday,monday,tuesday,wednesday,thursday,friday,saturday=my_first_date(dating)
# print(sunday)
# print(monday)
# print(tuesday)
# print(wednesday)
# print(thursday)
# print(friday)
# print(saturday)
#loop
# for i in range(1,11):
#     i = i*3
#     if i == 12:
         
#         continue
#     print(i)
#control statement
# copy of local variable
def welcome_user(name):
    greeting = "Hello " + name + "!"
 
    print(greeting)

welcome_user("User")
# #global scope
# balance = 12.55
# name = "Lilia"
 
# def withdraw_money(amount):#withdrawl_fuction
#     result = balance - amount
#     print("Hello " + name + " your balance remaining is: $" + str(result))
#     return amount
 
# withdraw_money(2)
# print("Save your money " + name + "!")
#global
# balance = 50000
# name = "Harsh"
# def withdraw(amount):
#     result= balance - amount
#     print("Hello" + "  " +name + "your remaining balance is "+ str(result))
# withdraw(1000)
# print("please don't waste ur money")
# def outer_func():
#     location = "Inside the outer function!"

#     def inner_func():
#         location = "Inside the inner function!"
#         print(location)

#     inner_func()

#     print(location)

# outer_func()
# Function to print the balance
# def print_balance(): 
#     balance = 1000  # Defining the balance inside the function
#     print("Your balance is $" + str(balance))

# # Function to deduct a certain amount from the balance
# def deduct(balance, amount):
#     # Ensure we pass the balance as a parameter and return the new balance
#     new_balance = balance - amount
#     print("Your new balance is $" + str(new_balance))
#     return new_balance  # Returning the new balance to use it later

# # Function to calculate interest on savings
# def calculate_interest_on_savings(savings):
#     print("You will gain interest on: $" + str(savings))

#     # Nested function to calculate taxes
#     def calculate_taxes():
#         tax_amount = savings * 0.13  # Tax is 13% of savings
#         print("You will be taxed: $" + str(tax_amount))
    
#     calculate_taxes()

# # Example usage:
# balance = 1000
# print_balance()  # Print initial balance
# deduct(balance, 200)  # Deduct an amount (e.g., 200)
# calculate_interest_on_savings(500)  # Calculate interest and taxes on savings
# append the size
# def append_size(my_list):
#     length=len(my_list)
#     my_list.append(length)
#     return my_list
# print(append_size([5,6,8]))
# def append_my_name(input_my_name):
#     my_name = "harsh gupta"
#     input_my_name.append(my_name)
#     return input_my_name
# print(append_my_name(["happy","lucky"]))
# def my_list(input_list):
#     for i in range(0, 3):
#         input_list.append(input_list[-1] + input_list[-2])
#     return input_list

# # Test the function with an initial list
# print(my_list([1,1]))  # Example starting list
# def junk_oppo(my_name):
#     for i in range(0,5):
#         my_name.append(my_name[-1] + my_name[-2])
#     return my_name
# print(junk_oppo([1,1]))
# input strn sand output 1
#count
# def count_alpha(nums):
#     count = 0
#     for i in nums:
#         if i%20 == 0:
#             count += 1
#     return count 
# print(count_alpha([10,20,30,40,50,60,70,80]))
# when i write my name output will be my phone number
# my_name =["harsh gupta","abhishek gupta","rahul","honey","kumar","rastogi","khalsa"]
# n = input("enter the value")
# if n == my_name[0]:
#     print(7453957724)
# elif n == my_name[1]:
#     print(8595999999)   
# name_to_number = {
#      "Harsh Gupta": "7453957724",
#     "papa":"9412535302",
#     "didi":"8433087245"
#  } 
# user_name = input("enter the value name")
# if user_name in name_to_number:
#     print("Your name is "+name_to_number[user_name])
# else:
#     print("name not found")
# def odd_nums(lst):
#     ghar = []
    
#     for item in lst:
        
#       if item % 2 == 1:
#           ghar +=1
        
#     return lst
      
# print(odd_nums([2,4,8,12,45,63,78]))
# def odd_nums(lst):
#   for item in lst:
#     if item % 2 == 1:
#       print(item)
# odd_nums([4,8,10,12,14,16,18,20,24,28,27])
# factorial 
# def factorial_num(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n*factorial_num(n-1)
# number = int(input("Enter a number"))
# print("the factorial of" +str(number )+"is"+ str(factorial_num(number)))
#factorial define
# def factorial(n):
#     if n == 1 or n==0:
#         return 1
#     else:
#         return n*factorial(n-1)
# number = int(input("enter the value"))
# print(f"the factorial of {number} is {factorial(number)}")
#my name is first
# def first(names):
#     list = []
#     for name in names:
#         list.append("My name is =" + name)
#     return list
# print(first(["Harsh","Abhay","Gunjan","Pratha"]))
# deleting the even elements
# def delete_starting_evens(my_list):# isme humne yeh kiya hein ki agar 2 se divide nhi hoga toh loop break hojayega or age silicing ko forward ho jayega
#     for num in my_list:
#         if num % 2 != 0:
#             break
#         my_list = my_list[1:]
#     return my_list


# # Test cases
# print(delete_starting_evens([4, 8, 10, 11, 12, 15]))
# print(delete_starting_evens([4, 8, 10]))
# def    
# def deleting_starting_even(my_list):
#     for num in my_list:
#         if num%2 != 0:
#             break
#         my_list = my_list[1:]
#     return my_list
# print(deleting_starting_even([4,8,6,5,6,3,7]))
# for i in range(1,11):
#     if i == 7:
#         break
#     print(i*3)
# find odd number from the list
# def odd_num(lst):
#     for items in lst:
#         if items % 2 == 1:
#             print(items)
# odd_num([4,7,8,9,10,11,13])
#find the even_num from the list
# def even_num(lst):
#     for items in lst:
#         if items % 2 == 0:
#             print(items)
# even_num([4,5,6,1,2,3,7,8,9,88,55,44])  
# def twoSum(nums, target):
#     # Dictionary to store the value and its index
#     num_dict = {}
    
#     # Loop through the list
#     for i, num in enumerate(nums):
#         # Calculate the complement
#         complement = target - num
        
#         # If the complement exists in the dictionary, return the indices
#         if complement in num_dict:
#             return [num_dict[complement], i]
        
#         # Store the index of the current number in the dictionary
#         num_dict[num] = i
# nums = [2, 7, 11, 15]
# target = 9
# result = twoSum(nums, target)
# print(result)  # Output: [0, 1]
# topper or losser
# list = ["cheetan","raghav","firoz","oswasis","riya","kajal"]
# def topper_ty(topper):
#     first = list[0]
#     second = list[1]
#     third = list[2]
#     fourth = list[3]
#     fifth = list[4]
#     sixth = list[5]
#     return first,second,third,fourth,fifth,sixth
# alltime,secondtime,thirdtime,fourthtime,fifthtime,sixthtime = topper_ty(list)
# print(alltime)
# print(secondtime)
# print(thirdtime)
# print(fourthtime)
# print(fifthtime)
# print(sixthtime)
# input two number
# import math
# a = input("enter the value")
# b = input("enter the value")
# c  = ( int a % int b)
# print(c)
#include <iostream>
#include <string>
#include <algorithm>
# Function to check if a string is a palindrome
# Function to check if a string is a palindrome
def is_palindrome(s):

    s = s.replace(" ", "").lower()
    
    
    return s == s[::-1]


user_input = input("Enter a word or phrase: ")


if is_palindrome(user_input):
    print(f"'{user_input}' is a palindrome.")
else:
    print(f"'{user_input}' is not a palindrome.")
def is_palindrome(s):
    s = s.replace("  ","").lower()
    return s == s[::-1]
user = input("enter the word  :")
if is_palindrome(user):
    print(user,"user,is_palindrome")
else:
    (user,"user',not palindrome")
#calculator

# def calculator():
#     print("select the operation")
#     print("1. addition")
#     print("2. substraction")
#     print("3. multiplication")
#     print("4. division")
#     choice = input("enter the value 1/2/3/4  ")
#     num1 = int(input("enter the value:   "))
#     num2= int(input("enter the value  "))
#     if choice == "1":
#         result = num1 + num2
#         print(f"{num1} + {num2}= {result}")
#     elif choice == '2':
#         result = num1 - num2
#         print(f"{num1} - {num2}={result}")
#     elif choice == '3':
#         result = num1*num2
#         print(f"{num1}*{num2}={result}")
#     elif choice == '4':
#         result = num1 / num2
#         print(f"{num1}/{num2}={result}")
#     else:
#         print("error")
# calculator()
#ladka yeah ladki
# for i in range(10):  # You can set the range to any number of iterations
#     person = input("Enter 'boy' or 'girl': ").lower()  # Convert input to lowercase for consistency
#     if person == 'boy':
#         print("Boy entered, breaking the loop.")
#         break  # Breaks the loop if 'boy' is entered
#     elif person == 'girl':
#         print("Girl entered, loop continues.")
#     else:
#         print("Invalid input, please enter 'boy' or 'girl'.")
# if (0==False):
#     print("i love u")
# else:
    # print("i hate u")
# if (3>2)>1:
#     print('True')
# else:
#     print('false')

founders_of_shark_tank =["ritesh aggrawal","deepinder goyal","vineeta","anupam","aman gupta"]
def founder(bill):
    first = founders_of_shark_tank[0]
    second = founders_of_shark_tank[1]
    third = founders_of_shark_tank[2]
    fourth = founders_of_shark_tank[3]
    fifth = founders_of_shark_tank[4]
    return first , second , third , fourth ,fifth 
x,y,z,xy,xx = founder(founders_of_shark_tank)
print(x)
print(y)
print(z)
print(xy)
print(xx)


    
            
    
