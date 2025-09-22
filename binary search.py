def binary_search(list1,x):
    low = 0
    high = len(list1)-1
    mid = 0
    while low <=high:
        mid=(low + high)//2
        if list1[mid]== x:
            return mid
        elif list1[mid]>x:
            high=mid-1
        else:
            low=mid+1
            
    return -1

list1 = [1,2,3,4,5,6,7,8]
num=7
result = binary_search(list1,num) 
if result == -1:
    print("element not found")
else:
    print("element found at position",result)
    
        
