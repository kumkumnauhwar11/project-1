# class circle:

#     def __init__(self, radius):
#         self.radius = radius


#     def Area(self):
#         return 3.14 * self.radius * self.radius


#     def Parameter(self):
#         return 2 * 3.14 * self.radius
    
    
# circle_1 = circle(35)    

# print(circle_1.Area())
# print(circle_1.Parameter())




# class Employee:

#     def __init__(self, role, department, salary):
#         self.role = role
#         self.department = department
#         self.salary = salary


#     def show_details(self)    :
#         print(" Role of the employee: ", self.role)
#         print(" Deparrrtment of the employee: ", self.department)
#         print(" Salary of the employee: ", self.salary)



# class Engineer(Employee):

#     def __init__(self, name, age ):
#         self.name = name
#         self.age = age
        

#     # def __init__(self, role, department, salary):
#         super().__init__("engineer", "Web D", "60k")



# Employee_1 = Engineer("Akash pandey", 45)
# Employee_1.show_details()





class Order:

    def __init__(self,time,price):
        self.time = time
        self.price = price
    

    def __gt__(self,order_2):
        return self.price > order_2.price


Order_1 = Order(" cookies", 500)
order_2 = Order(" pizza ", 299)

print(Order_1 > order_2)




# https://youtube.com/playlist?list=PLsyeobzWxl7poL9JTVyndKe62ieoN-MZ3&si=nfMt6LzkpbcPSsn2