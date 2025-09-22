import math
num = int(input("Enter the value :"))

    
def is_prime(num):
    if num <=1:
        return False
    for i in range(2, int(math.sqrt(num)+1)):
        if num%i == 0:
            return False
    return True
n = is_prime(num)
print(n)
