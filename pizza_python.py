s_p = 15
m_p = 20
l_p = 25
print("Welcome to python pizza")
size = input("what size u want ? S,M or L")
pepperoni = input("Do you want pepperoni on your pizza? Y OR N ")
extra_cheese = input("Do u want extra cheese ? Y or N")
if size == 's':
    bill = s_p 
    if pepperoni == 'y':
        bill = s_p + 2
        if extra_cheese == 'y':
            bill = s_p +2+1
        else:
            bill = s_p + 2
    else:
        bill = s_p
elif size == 'm':
    bill = m_p
    if pepperoni == 'y':
        bill = m_p + 2
        if extra_cheese == 'y':
            bill = m_p +2+1
        else:
            bill = m_p + 2
    else:
        bill = s_p
elif size == 'l':
    bill = l_p
    if pepperoni == 'y':
        bill = l_p + 2
        if extra_cheese == 'y':
            bill = l_p +2+1
        else:
            bill = l_p + 2
    else:
        bill = l_p
else:
    print(" invalid syntax ")
print(f" your favourite pizza amount {bill}")
    
        
        
            
            
        
         
        
    
        
