import math
# formula = sqrt(s*(s-a)*(s-b)*(s-c)))
a = float(input("Enter the value:"))
b = float(input("Enter the value:"))
c = float(input("Enter the value:"))
print(a,b,c)
S = (a+b+c)/2
area = math.sqrt(S*(S-a)*(S-b)*(S-c))
print("Area =" + str(area))