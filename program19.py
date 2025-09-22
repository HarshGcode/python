print("python program def program")
print("Name:- Harsh Gupta")
print("Admission no.23scse1040542")

def factorial(n):
 if n==0 or n==1:
  return 1
 else:
  return n*factorial(n-1)
print(factorial(10))