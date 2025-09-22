# def reverse_string(str1):
#     rstr1 = ""  # Initialize with an empty string
#     index = len(str1)
#     while index > 0:
#         rstr1 += str1[index - 1]
#         index = index - 1
#     return rstr1

# print(reverse_string("1234abcd"))
def reverse_string2(str1):
    reversestart=" "
    index = len(str1)
    while index >0:
        reversestart += str1[index-1]
        index -= 1
    return reversestart
print(reverse_string2("HarshGupta"))