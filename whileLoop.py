#question 1
# print("these are the numbers from 1 to 100.")
# i = 1
# while i<= 100:
#     print(i)
#     i+=1

# print("the is the end of the program.")



#question 2
# print("these are the numbers from 100 to 1.")
# i = 100
# while i >= 1:
#     print(i)
#     i-=1
# print("these r the reverse counting.")    



#question 3
# print("this is the multiplication table of the given number.")
# a = int(input("enter a number: "))
# i = 1
# while i<=10:
#     print(a*i)
#     i+=1



#question 4
# print("This is a list of squares of 1 to 10.")
# i = 1
# while i<=10:
#     print(i*i)
#     i+=1



#question 5 
# print(" find the value of x.")
# # x = int(input("enter the value of x from the list."))
# tup = (1,4,9,16,25,36,49,64,81,100)
# x = int(input("enter the value of x from the list."))
# i = 0
# while i < len(tup):
#     if( tup[i] == x):
#         print("the value of X found at index,",i)
#     i+=1



#question 6
print(" sum of first n numbers: ")
n = int(input("enter the value to n: "))
i = 0
sum = 0
while i<= n:
    sum = sum + i
    print(sum)
    i = i + 1