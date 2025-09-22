print("python program to find out the avg set of integers")
print("Name:- Harsh Gupta")
print("Admission no. 23scse1040542")

num=int(int(input("How many no:")))
total_sum=0

for n in range(num):
    number=float(input("enter the the no:"))
    total_sum += number
#finding the average the no.
avg = total_sum/num
print(avg)