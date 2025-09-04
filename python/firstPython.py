# a = int(input("enter a number: "))
# b = int(input("enter a number: "))
# print(" the sum of the given numbers is " , (a+b))


# a = float(input(" enter the side of a square: "))
# print("the area of the quare is: ", (a*a))


# a = float(input( "enter the number 1: "))
# b = float(input( "enter the number 2: "))
# c = float(input( "enter the number 3: "))
# sum = a+b+c
# print("the sum of the given numbers  is: " ,sum)
# print("the average of the given numbers  is: " , (sum/3))

# a = input("enter the password: ")
# b = "12345@"
# if a==b:
#     print(" welcome!")
# else:
#     print(" wrong password, sorrry")
  





#list are mutable in pyhton.
# a = [23,46,89]
# print(a)
# print( a[2])   # print the indexed value
# print(a.sort(reverse=False)) #this is asccending order.
# print(a.sort(reverse=True)) #decending order.
# print(a.append(2))  # add the elements
# print(a[1: ]) #list slicing 
# a.reverse()
# print(a)
# a.insert(0,66) #insert the value at the specific index
# print(a)
# a.remove(12) # this will remove 12 from the list
# print(a)
# a.pop(0) #pop the value at the given index.
# print(a)



# tuple are immutable  i.e. we can't change the values once 
# saved it is necessary in tuple to mark comma if there is
#  only single value in the tuple.if this is not done so,
#  then, the value can be considered as int float string.
#  so int order to make a tuple a tuple we have to mark a
#  comma after this.



# creating an empty tuple.
# tuple = ()
# print(tuple)
# print(type(tuple))


# #creting a tuple wiwth single value
# t1 = (1,)
# print(t1)
# print(type(t1))  #type is tuple



# t2 = (1)
# t3 = ("1")
# t4 = (1.2)
# print(type(t2))  #type is int
# print(type(t3))  #type is string
# print(type(t4))  #typw is float


#methods in tuple.
t = (1,2,3,4,5,6,1,1,1,)
print(t.count(8)) #0
print(t.count(1)) #4


