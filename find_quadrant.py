def find_qudrant(angle):
    angle %= 360
    if angle == 0 or angle == 360:
        print(f"{angle} its positive angle")
    elif angle == 90:
        print(f"{angle} its a positive angle")
    elif angle == 180:
        print(f"{angle} its a neg angle in x axis")
    elif angle == 270:
        print(f"{angle} it's negative angle in y axis")
    elif 0< angle <90:
        print(f"{angle} it's positive in quad 1")
    elif 90< angle < 180:
        print(f"{angle} it's quad 2")
    
    elif 180< angle < 270:
        print(f"{angle} it's quad 3")
    elif 270< angle < 360:
        print(f"{angle} it's quad 4")
# input
angle = float(input("Enter the degree  :"))
find_qudrant(angle)
    