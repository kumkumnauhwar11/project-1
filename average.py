print("this is your result.")

class Average:
    school  = " APS Public School, Mathura"

    def __init__(self, name, marks):

        self.name = name
        self.marks = marks

    def  avg(self):

        sum = 0

        print(" The name of the student is: ", self.name)
        print(" Tha marks of", self.name ," is: ", self.marks)

        for i in self.marks:

            sum = sum + i
    
        print("hello, ", self.name, " this is the average of your marks: ",sum/3 )

        @staticmethod
        def hello():
            print("hello")

a = input("enter your name: ")
n = int(input("enter the number of subjects: "))
b = []

for i in range(n):
    data = int(input("enter elements to the list."))
    b.append(data)

print(b)

average_marks_s1 = Average(a,b)
average_marks_s1.avg()

average_marks_s1.hello()

        