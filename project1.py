print("Road map provides project")
level = input("enter f for fresher and e for experienced")
if level == "f":
    interest = int(input('enter 1 - web deve 2- app dev 3 - ds, ml, ai'))
    if interest == 1:
        print("web dev")
    elif interest == 2:
        print("app dev")
    elif interest == 3:
        print("ds, ml , ai")
    else:
        print("invalid")
if level == 'E':
    interest = int(input("Enter the value 1 - Data analytics 2 - cloud computing 3 - front-end"))
    if interest == 1:
        print("Data Analytics")
    elif interest == 2:
        print("Cloud Computing")
    elif interest == 3:
        print("Front-end")
    else:
        print("invalid no.") 
        
    
