# def prime_factors(n):
#     # Print the number of 2s that divide n
#     while n % 2 == 0:
#         print(2, end=' ')
#         n = n // 2

#     # n must be odd at this point, so we can skip even numbers
#     for i in range(3, int(n**0.5) + 1, 2):
#         # While i divides n, print i and divide n
#         while n % i == 0:
#             print(i, end=' ')
#             n = n // i

#     # This condition is to handle when n is a prime number
#     # greater than 2
#     if n > 2:
#         print(n)

# # Input from the user
# num = int(input("Enter a number: "))
# print(f"Prime factors of {num} are:", end=' ')
# prime_factors(num)# num value == n
# n = 15
# for i in range(3, int(n**0.5) + 1, 2):
#         # While i divides n, print i and divide n
#         while n % i == 0:
#             print(i, end=' ')
#             n = n // i0
#####################################################
#write  prgm to power of 2
# def is_power_of_two(n):
#     return n>0 and (n&(n-1)) == 0
# num = int(input("Enter the no."))
# if is_power_of_two(num):
#     print(f"{num}  it's power of 2 ")
# else:
#     print(f"{num}  is not power of 2")
#####################################################
def find_quadrant(angle):
    angle = angle % 360
    if angle == 0 or angle == 360:
        print(f"{angle}° lies on the positive x-axis.")
    elif angle == 90:
        print(f"{angle}° lies on the positive y-axis.")
    elif angle == 180:
        print(f"{angle}° lies on the negative x-axis.")
    elif angle == 270:
        print(f"{angle}° lies on the negative y-axis.")
    elif 0 < angle < 90:
        print(f"{angle}° is in Quadrant 1.")
    elif 90 < angle < 180:
        print(f"{angle}° is in Quadrant 2.")
    elif 180 < angle < 270:
        print(f"{angle}° is in Quadrant 3.")
    elif 270 < angle < 360:
        print(f"{angle}° is in Quadrant 4.")

# Input from the user
angle = float(input("Enter an angle in degrees: "))
find_quadrant(angle)