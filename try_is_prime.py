import math 

num = int(input("enter the value  :"))
def is_prime_no(num):
    if num <= 1:
        return False
    for i in range(2,int(math.sqrt(num)+1)):
        if i % 2 == 0:
            return False
    return True
user = is_prime_no(num)
print(user)