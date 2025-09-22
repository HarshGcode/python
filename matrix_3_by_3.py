
import math

# Function to check if a number is prime
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True


def print_prime_matrix():
    prime_list = []
    num = 2  # Start checking for primes from 2 onwards

   
    while len(prime_list) < 25:
        if is_prime(num):
            prime_list.append(num)
        num += 1

    
    index = 0
    for i in range(3):
        for j in range(3):
            print(prime_list[index], end=' ')
            index += 1
        print() 
print_prime_matrix()
# prime_list = [2,3,5,7,9,11,13,17,19]
# index = 0
# for i in range(3):
#     for j in range(3):
#         print(prime_list[index], end=' ')
#         index += 1
#     print()