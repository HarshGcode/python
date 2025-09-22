marks1 = int(input("Enter the value :"))
marks2 = int(input("Enter the value :"))
marks3 = int(input("Enter the value :"))
marks4 = int(input("Enter the value :"))
total = marks1 + marks2 + marks3 + marks4
avg = total/4
if (avg >= 75):
    print("Distinction")
elif(avg >= 65 and avg < 75):
    print("First Division")
elif(avg >= 50 and avg < 50):
    print("Third Division")
else:
    print("Fail")                                                                                                                                                                                                                            