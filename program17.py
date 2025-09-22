print("python program calculate the roots by using quardratic formula")
print("Name:-Harsh Gupta")
print("Admission no.23scse1040542")

import math

a=int(input("Enter the no."))
b=int(input("Enter the no."))
c=int(input("Enter the no."))

d=b**2-4*a*c

if d==0:
    root1=(-b)/2-a
    root2=root1
    print("The roots are real and equal:Root1=",root1)
    
elif d>0:
    root1=(-b+math.sqrt(d))/(2*a)
    root2=(-b-math.sqrt(d))/(2*a)
    print("the roots are real and distinct:Root1 =",root1,"Root2=",root2)
else:
    print("The root are imaginary")