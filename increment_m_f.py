ch = input("Enter the sex of employee (m or f): ")
salary = int(input("Enter the salary: "))
if ch == "m":
    bonus = salary * 0.005
elif ch == "f":
    bonus = salary * 0.10
else:
    bonus = 0  # In case an invalid input is entered
amt_to_be_paid = salary + bonus
print("Salary =", salary)
print("Bonus =", bonus)
print("*********************************")
print("Amount to be paid =", amt_to_be_paid)
