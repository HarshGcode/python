print("python program check whether number is even or not")
print("Name:-Harsh Gupta")
print("Admission no.23scse1040542")

n=int(input("Enter the no."))
if n<2:
    print("not a prime no.")
else:
    for i in range (2,n):
        if n%i==0:
            print("not a prime")
            break
        else:
            print("number is prime")