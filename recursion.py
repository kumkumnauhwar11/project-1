#question 1

# def fact(a):
#     if (a == 0 or a == 1):
#         return 1
#     else:
#         return a * fact(a-1)

# x = int(input(" enter a number to find factorial of that: "))
# print(fact(x))



#question 2

print("print the sum of first n numbers.")

def sum(n):
    if (n == 0):
        return 0
    return sum(n-1) + n

x = int( input("enter the value to x: "))
total = sum(x)
print(sum)