# a = int(input("Enter the value   :"))
# b = int(input("Enter the value   :"))
# if a == b:
#     print('they are equal')
# else:
#     print("they are not equal")
#################################
# char = input("Enter the value: ")
# x = len(char)
# if 'A' <= char <= 'Z':
#     print("It's upper case")
# elif 'a' <= char <= 'z':
#     print("It's lower case")
# else:
#     print("It's not an alphabet")
# print(x)
####################################
# leap year ppp:
# year = int(input("Enter the year  :"))
# if year % 4 == 0:
#     if year % 100 == 0:
#         if year % 400 == 0:
#             print(f"{year}, it's a leap year")
#         else:
#             print(f"{year}, it's not a leap year")
#     else:
#         print(f"{year}, it's not a leap year")
# else:
#     print(f"{year}, its not a leap year")
#################################################
# import math
# n = float(input("Enter the value   :"))
# g = math.sqrt(n)
# print(g)
#################################################
# def sum_of_series(n):
#     total = 0
#     for i in range(1, n+1):
#         total += i
#     return total
# n = int(input("enter the value   :"))
# result = sum_of_series(n)
# print(f"sum of no.{result}")
#############################################
# n = int(input('Enter the value  :'))
# for i in range(1,n+1):
#     print(f"number -{i},square- {i**2}, cube - {i**3}")
# user = input("Enter the character  :")
# i = len(user)
# while i >= 0:
#     if i >= 6:
#         break
#     print("Quit")
# print()
###############################################################

# while True:
#     user = input("Enter five words ")
#     if len(user)<= 6:
#         print("Write it again ")
#     else:
#         print(f"length of user {len(user)}")
##############################################
# Student_x = int(input("Enter the marks for Class X: "))
# Student_xii = int(input("Enter the marks for Class XII: "))
# Student_G = int(input("Enter the graduation marks: "))
# Student_C = input("Choose your subject (science, commerce, or arts): ").lower()

# if Student_x >= 80:
#     if Student_xii >= 80:
#         if Student_G >= 70:
#             print("You are eligible for PG.")
#         elif Student_C in ['commerce', 'science', 'arts']:
#             print("You are eligible for pursuing PG, but with a condition.")
#             print("5 marks will be deducted from your graduation marks:", Student_G - 5)
#         else:
#             print("Invalid subject choice.")
#     else:
#         print("You are not eligible to pursue PG due to Class XII marks.")
# else:
#     print("You are not eligible to pursue PG due to Class X marks.")
#################################################################################
# N = 5
# for i in range(1,N+1):
#     # decrement the range
#     for k in range(i,0,-1):
#         print(k,end = '')
#     # increment the range
#     for j in range(2,i+1):
#         print(j,end = '')
#     print()
####################################################################################
# name = input("Enter your name: ")
# N = len(name)

# for i in range(1, N+1):
#     # Decrement: print characters in reverse order
#     for k in range(i, 0, -1):
#         print(name[k-1], end='')  # Access characters by index
#     # Increment: print characters in normal order
#     for j in range(2, i+1):
#         print(name[j-1], end='')  # Access characters by index
#     print()  # Move to the next line after each row
##################################################################
# number = int(input("Enter the value   :"))
# for i in range(len(number)):
#     print(number[0:i])
###################################################################
# user = int(input("Enter the value :"))                          #
# user = int(input("Enter the value :"))                          #
# user = int(input("Enter the value :"))                          #
# user = int(input("Enter the value :"))                          #
# user = int(input("Enter the value :"))                          #
# user = int(input("Enter the value :"))                          #
# count = 0
# for i in range(1,user+1):
#     count += i
# print(count/user,end = "  " )
###################################################################
# even_count = 0
# even_sum =0
# odd_count =0
# odd_sum = 0
# while True:
#     num = int(input("Enter the no.  :"))
#     if num == -1:
#         break
#     if num % 2 == 0:
#         even_count += 1
#         even_sum += num
#     else:
#         odd_count += 1
#         odd_sum += num
# if even_count > 0:
#     even_avg = even_sum/even_count
# else:
#     even_avg = 0
# if odd_count > 0:
#     odd_avg = odd_sum / odd_count
# else:
#     odd_avg = 0
# print("\nEven Numbers:")
# print(f"Count: {even_count}, Sum: {even_sum}, Average: {even_avg:.2f}")
# print("\nOdd Numbers:")
# print(f"Count: {odd_count}, Sum: {odd_sum}, Average: {odd_avg:.2f}")
