negatives = 0
positives =0
zeroes = 0
print("Enter -1 to exit......")
while(1):
    num = int(input("Enter the value : "))
    if(num == -1):
        break
    if(num == 0):
        zeroes += 1
    elif(num>0):
        positives += 1
    else:
        negatives += 1