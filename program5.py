print("python program to display the sum of n num er using list")
print("Name:- Harsh Gupta")
print("Admission no. 23scse1040542")
Total = 0

#let say we have give a list as
list1=[3,5,10,18,21]

Total_Element = len(list1)
print("total no. of element",Total_Element)

#iterate each element in list
#and add then in variable total
for ele in range(0,len(list1)):
    Total=Total+list1[ele]
    
    #print total value
print(Total)