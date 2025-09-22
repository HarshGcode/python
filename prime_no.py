import math

# Function to check if a number is prime
def is_prime(num):
    if num < 1:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

# Function to get the next prime number after a given number
def next_prime(num):
    num += 1  # Start checking from the next number
    while not is_prime(num):
        num += 1
    return num

# Get user input
user_input = int(input("Enter a number: "))

# Find the first prime number after the user input
prime_numbers = []
next_prime_num = next_prime(user_input)

# Find the next 9 prime numbers
for _ in range(9):
    prime_numbers.append(next_prime_num)
    next_prime_num = next_prime(next_prime_num)

# Create a 3x3 matrix using the prime numbers
matrix = []
for i in range(3):
    row = prime_numbers[i * 3:(i + 1) * 3]
    matrix.append(row)

# Print the 3x3 matrix
print("\n3x3 Matrix of Prime Numbers:")
for row in matrix:
    print(row)
