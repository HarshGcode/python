print("python program to find the sum of digit of an integer using a while loop")
print("Name:-Harsh Gupta")
print("Admission no.23scse1040542")

n=int(input("Enter the number"))
sum=0
num=n
while n!=0:
    r=n%10
sum=sum+r
n=n//10
print("the sum of",num,"is",sum)