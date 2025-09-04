# # print("now the concept of oops is here:- ")

# class Car:

#     def __init__(self, color, brand):
    
#         self.color = color
#         self.brand = brand
#         print("Adding new data to the Database.....!")

# car1 = Car("blue","honda")
# print(car1.color)
# print(car1.brand)

# car2 = Car("pink","mercedes")
# print(car2.color)
# print(car2.brand)

# car3 = Car("yellow","lemborgini")
# print(car3.color)
# print(car3.brand)



#question 2

# adding the average makrs of a sudent
#  of n subjects. and addaing his name as well too.

class Student:

    def __init__(self,name, maths,physics,chemistry):
        # name = input("enter  the name of the student.")
        self.name = name
        # name = input("enter  the marks of the student.")
        self.maths = maths
        # name = input("enter  the physics marks of the student.")
        self.physics = physics
        # name = input("enter  the chemistry marks of the student.")
        self.chemistry = chemistry

        print(" this is the data of a new student.")
    
    def show_results(self):
         
         print("enter the name of the student: ", self.name)
         print("Marks for mathematics: ", self.maths)
         print("Marks for physics: ", self.physics)
         print("Marks for chemistry: ", self.chemistry)



a = input("enter the name: ")
b = input("enter the maths marks: ")
c= input("enter the physics marks: ")
d = input("enter the chemistry marks: ")

student1 = Student(a,b,c,d)
student1.show_results()


# a = input("enter the name: ")
# b = input("enter the maths marks: ")
# c= input("enter the physics marks: ")
# d = input("enter the chemistry marks: ")

student2 = Student(a,b,c,d)
student2.show_results()

# a = input("enter the name: ")
# b = input("enter the maths marks: ")
# c= input("enter the physics marks: ")
# d = input("enter the chemistry marks: ")

student3 = Student(a,b,c,d)
student3.show_results()




