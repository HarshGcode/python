total_even =0
total_odd =0
while(1):
    num = int(input("enter the value    : []"))
    if(num==-1):
        break
    iseven = 0
    for i in range(0,num+1):
        if(num%2 ==0):
            iseven = True
            break
    if(iseven):
        total_even += 1
    else:
        total_odd+= 1
print("total even  :",total_even,end= " ")
print("total odd  :",total_odd,end = "  ")
            