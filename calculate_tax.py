# if income is less than 300000 then no tax
# if taxable income is 300000- 700000 then charge 5% tax
# if taxable income is 700000 - 1000000 then charge 10% ax
# if taxable income is is above then 1500000 then charge 30% tax
Mini1 = 300001
Max1 = 700000
Rate1 = 0.05
Min2 = 700001
Max2 = 1000000
Rate2 = 0.10
Min3 = 1000001
Max3 = 1200000
Rate3 = 0.15
Mini4 = 1200001
Max4 = 1500000
Rate4 = 0.20
Mini5 = 1500001
Rate5 = 0.30

income = int(input("Enter the income: "))
taxable_income = income - 300000

if taxable_income <= 0:
    tax = 0
elif taxable_income <= Max1:
    tax = taxable_income * Rate1
elif taxable_income <= Max2:
    tax =  (taxable_income - Max1) * Rate2 + (Max1 - Mini1) * Rate1 
elif taxable_income <= Max3:
    tax = (Max1 - Mini1) * Rate1 + (Max2 - Max1) * Rate2 + (taxable_income - Max2) * Rate3
elif taxable_income <= Max4:
    tax = (Max1 - Mini1) * Rate1 + (Max2 - Max1) * Rate2 + (Max3 - Max2) * Rate3 + (taxable_income - Max3) * Rate4
else:
    tax = (Max1 - Mini1) * Rate1 + (Max2 - Max1) * Rate2 + (Max3 - Max2) * Rate3 + (Max4 - Max3) * Rate4 + (taxable_income - Max4) * Rate5

print("Tax =", tax)
