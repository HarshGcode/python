print("python program to find the geometric mean")
print("Namr:-Harsh Gupta")
print("Admission no. 23scse1040542")


multiply=1
lst = []
n = int(input("Enter the no. of element,N:"))
#iterating till the range
for i in range(0,n):
    ele = int(input())
    #adding the element
    lst.append(ele)
print(lst)
#then we find its geometric mean
multiply = 1
n=len(lst)
for i in lst:
    multiply=(multiply)*(i)
geometric_mean =(multiply)**(1/n)
print("The Geometric mean is:",+str(geometric_mean))
