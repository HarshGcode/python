# try:
    
#     with open("C:\\Users\\Harsh Gupta\\OneDrive\\Desktop\\python\\Harsh123.txt", "r") as f2:
#         with open("C:\\Users\\Harsh Gupta\\OneDrive\\Desktop\\python\\Har.txt", "w") as f3:
#             for i in f2:
#                 f3.write(i)
        
    
# except:
#     print("file is not created")
# else:
#     f2.close()
#     print("file closed")
# # print("data wrote  successfully")
import os
if os.path.exists("C:\\Users\\Harsh Gupta\\OneDrive\\Desktop\\python\\Har.txt"):
    os.remove("C:\\Users\\Harsh Gupta\\OneDrive\\Desktop\\python\\Har.txt")
    print("file deleted successfully")

