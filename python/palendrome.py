print('thi is a list to check whether the' \
' given list is palwndrome or not. ')
list1 = [ 1,2,3,4,5,4,3,2,1]
list2 = [1,2,3,4,5]
copied_list1 = list1.copy()
copied_list1.reverse()
if(copied_list1 == list1):
 print("palendrome")
else:
 print("not palindrome")

 
copied_list2 = list2.copy()
copied_list2.reverse()
if(copied_list2 == list2):
 print("palendrome")
else:
 print("not palindrome")
