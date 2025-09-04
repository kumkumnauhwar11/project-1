#question 1
# print("print the even numbers using for loop.")
# for i in range ( 1, 11):
#     if i %2 == 0:
#        print(i)



#question 2
# print("print the elemnet of rhe list using for loop.")
# list = [1,4,9,16,25,36,49,64,81,100]
# for i in list:
#     print(i)



#question 3 
# print(" find the element from the given list")
# li = (1,4,9,16,25,36,49,64,81,100)
# x = int(input("enter the value to x: "))
# idx = 0
# for i in li:
#     if( i == x):
#         print(" X is found at the index,", idx)
#     else:
#         print(" not found.")
#     idx+=1    



#question 4
# print("print  1 to 10 numbers ")
# print(range(11))



#question 5
print(" factorial of  a number: ")
a = int(input(" enter the number to print factotial: "))
fact = 1
for i in range( 1,a+1):
    fact*= i
print("the fact of the given number is", fact)