print("PYTHON PROGRAM ")
print("Name:-Harsh Gupta")
print("Admission no.23scse1040542")

def linear_search(arr,a,b):
 for i in range(0,a):
  if(arr[i]==b):
      return 1
      return -1
arr=[9,7,5,3,1]
print("the array given is",arr)
b=5
print("element to be found is",b)
a=len(arr)
index = linear_search(arr,a,b)
if(index == -1):
      print('element is not in  list')
else:
      print('index of the element',index)
      

    