#quesrion 1

# print(" average of 3 numbers:")
# def avg( a,b,c):
#     sum = a+b+c
#     average = sum/3
#     return(average)

# x= int(input("enter number 1: "))
# y= int(input("enter number 2: "))
# z= int(input("enter number 3: "))
# print(avg(x,y,z))



#question 2

# print(" print the length of the list using function.")
# list_1 = ["a","b","c","d"]
# list_2 = ["aa","bb","cc","dd"]

# def function_to_call_lists(list):
#     print(len(list))

# function_to_call_lists(list_1)
# function_to_call_lists(list_2)

# def print_list(list):
#     for i in list:
#         print(i,end = " ")

# print_list(list_1)
# print_list(list_2)



#question 3

# print(" print the ement in a single line.")

# list_1 = [ "a", "b" ,"c" , "d", "e"]

# def print_list(list):
#     for i in list:
#         print(i)

# print_list(list_1)



#question 4

# print("find the factorial: ")

# def fact(a):
#    fact = 1
#    for i in range(1,a+1):
#       fact*=i
#    return fact
         
# x = int(input(" enter a number: "))
# print(fact(x))



# quesion 5
# print(" convert  american dollar to indian rupees.")

# def convert(A):
#    inr = 83*A
#    print( A, "USD = ", inr," INR")

# X = float(input("enter the USD value."))
# convert(X)



#QUESTION 6
print(" print odd if numer id odd else print even. ")

def even_odd(a):
    if a%2 == 0:
        return(" EVEN")
    else:
        return("ODD")
    
x = int(input(" enter a number"))
print(even_odd(x))