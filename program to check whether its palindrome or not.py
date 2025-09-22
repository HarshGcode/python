str1 = "Redivider"
str1 = str1.casefold()
for i in range (len(str1)//2+1):
    if str1[i] != str1[-(i+1)]:
        print("Not Palindrome")
        break
    else:
        print("Palindrome")