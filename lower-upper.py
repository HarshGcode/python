ch = input("enter the character")
if(ch >= "A" and ch <= "Z"):
    ch = ch.lower()
    print("The entered character was in uppercase. in lowercase it is: "+ch)
else:
    ch = ch.upper()
    print(" The entered character was in lowecase. in uppercase it is :" +ch)