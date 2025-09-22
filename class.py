# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# person = Person("h")
# person_1 = Person(20)

# # Safely access the 'name' attribute if it exists
# if hasattr(person, 'name'):
#     print(f"Name: {person.name}")
# else:
#     print("No attribute 'name' found.",person_1.age)
# class Circle: # class its mean s blueprint
#     pi = 3.14 # class variable once declare it same in all instance
#     def __init__(self,diameter): # initialise the constructor
#         print("Creating circle with diameter {d}".format(d = diameter)) 
#         # add assignment for sel.radius here:
#         self.radius =  diameter/2  
#     def circumference(self): # method 
#         return 2*self.pi*self.radius
# medium_pizza = Circle(12) # obj medium_pizza and constructor Circle(12)  
# teaching_table = Circle(36) # obj teaching_table and constructor Circle(36)
# round_room = Circle(11460) # obj round_room and constructor Circle(11460)
# print(medium_pizza.circumference()) 
# print(teaching_table.circumference())
# print(round_room.circumference())
# class FakeDict:
#   pass
# fake_dict = FakeDict()
# fake_dict.attribute = "cool"
# print(dir(fake_dict))
