class Fees_Details:

    def __init__(self, name, dues):
        self.name = name
        # self.course = course
        # self.branch = branch
        self.dues = dues

    def Dues_reciept(self, amount):
        # if self.dues > 0:
        #     print(self.name, "You have not yet clear your dues of amount,", self.dues)
        
        if self.dues == amount:
            self.dues-=amount
            print(self.name,"Your dues has cleared.")

        elif self.dues> amount:
            self.dues-=amount
            print( self.name, " You have still the dues.,",self.dues)
        
        elif self.dues < amount:
            extra_deposit = amount- self.dues
            self.dues = 0
            print(self.name,"your dues has been cleard and the extra amount paid: ", extra_deposit)
            print("The amount,", extra_deposit," will be added to your account.")  

        else:
            print(self.name,", kindly clear your dues.")    

    def Fees_status(self):

        if self.dues == 0:
            print("Thank you!", self.name," your fees has submitted")

        else:
            print(" kindly submit your fees, otherwise the fine will be added.")    


student_1 = Fees_Details(" AKASH JHA ", 20000)

student_1.Dues_reciept(20000)
student_1.Fees_status()

student_1.Dues_reciept(9000)
student_1.Fees_status()


student_1.Dues_reciept(1000)
student_1.Fees_status()

student_1.Dues_reciept(5000)
student_1.Fees_status()

student_1.Dues_reciept(5000)
student_1.Fees_status()


