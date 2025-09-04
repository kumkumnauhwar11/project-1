# print("this is a code to open any file.")

# f = open("b.txt", "a")
# f.write("\n hello!!, i'm kumkum.")
# f.write("\n so are u ready to dive int this silly world?")

# # f.write("I'm adding this daata to the file to check the function of" \
# # "write mode in the file ")

# f.close()



# question 1

# creating a new file "practice. txt" using python.
#add the following data in it:
# hi everyone
# we are learning file I/O
# using java
# i like programming in java.

# with open("c.txt", "a") as file:
#     # data - file.read()
#     file.write("\n Hi, everyone.\n we are learning file I\O" \
#     ".\n using java. \n i like programming in java")




#question 2
# new package to remove the files

# import os 
# os.remove("b.txt")




#uqestion 3
# Replacing the data of the files.

# with open("c.txt","r") as f:
#     dataOfFile = f.read()

#     new_data_to_add = dataOfFile.replace("java", "pyhton")
#     print(new_data_to_add)

#     with open("c.txt","w") as f:
#         f.write(new_data_to_add)




#queation 4
# def check_word():
# # search the word "learning" exists in the file or not.
#     word = "learning"
#     with open("c.txt", "r") as f:
#       data = f.read()
#     if(data.find(word) != -1):
#         print("found")
#     else:
#         print("not found") 


# def checck_lines():
#     word = "happy"
#     data = True
#     line_number = 1
#     with open("c.txt","r") as f:
#         while data:
#             data = f.readline()
#             if(word in data):
#                 print(line_number)
#                 return
#             line_number +=1   
#         else: 
#             print(" its not there")

            
# # word = input("enter the wors u want to search for: ")
# check_word()
# checck_lines()



#question 5

# from a file contaning numbers separated by comma,
#  print the count of even numbers.
count = 0
with open("file_containing_numbers.txt","r") as f:
    data = f.read()
    print(data)   

    nums = data.split(",")
    for value in nums :
        if(int(value) %2 == 0):
           count += 1

print(count)        
print("this is the count of the even numbers from the file")        








#question 3


#finding the average marks of the students.

# class Avg_marks:

#     college = " APJ Abdul Kalam "

#     def __init__(self,name,marks):

#         self.name = name
#         self.marks = marks

#     def avg(self):
#         sum = 0
#         for i in self.marks:
#             sum = sum + i
#         print("hello!",self.name,"your average of the all subjects is,", sum/5)

# s1 = Avg_marks("jeny jue", [23,45,67,89,12])
# s1.avg()
