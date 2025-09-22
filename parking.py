# char = input("Enter the char[c , t , b]")
# no_of_hrs = input("enter the time  :")
# if char == 'c':
#     print(no_of_hrs*char)
# elif char == 't':
#     print(no_of_hrs*char)
# elif char == 'b':
#     print(no_of_hrs*char)
def calculating_parking(vechile_type,hours):
    if vechile_type == 'c':
        rate_per_hrs = 20
    elif vechile_type == 'b':
        rate_per_hrs = 10
    elif vechile_type == 't':
        rate_per_hrs = 5
    total_charges = rate_per_hrs*hours
    return f" parking type of vechile {vechile_type} and no. of hrs { hours}"
vechile_type = input("Enter your vechile")
hours = int(input("Enter the hours"))
