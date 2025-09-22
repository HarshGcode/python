print("python program for factorial no.")
print("Name= Harsh Gupta")
print("Admission no. 23scse1040542")
#python progrm for factorial no.

def factorial(n):
    return 1 if(n==1 or n==0) else n*factorial(n-1)
num = 5
print(factorial(num))