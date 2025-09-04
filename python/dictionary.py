# DICT are mutable, unoredered,holds key- values
#dont allow duplicate keys


dict = {

    "name" : "kumkum",
    "course" : "b.tech",
    "branch" : " CSE",
    " section" : "B",
    "marks" : {
        "math" : 23,
        "phy" : 90,
        "chem" : 82,
    }
}
# print( dict["marks"]["chem"])
# print(dict)
# dict["name"] = " kabir jha"
# print(dict)

# method to print keys of dict
# print(dict.keys())


#mathod to print values only.
# print(dict.values())
# print(list(dict.keys()))



#practice questions:
#1) store the some key and vlaues in the dict.
# d = {
#     "cat": "a small animal",
#     "table" : ("a piece of furniture", " list of fact and figure")
# }
# print(d)



#2) enter 3 subjects names to the dict
# marks = {}
# a = input(" enter the marks of physics: ")
# marks.update({"physics" : a })
# print(marks)

# b = input(" enter the marks of physics: ")
# marks.update({"chemistry" : b })
# print(marks)

# c = input(" enter the marks of physics: ")
# marks.update({"math" : c })
# print(marks)




#store 9 and 9.0 in a set
Store = {
    ("int" , 9),
    ("float" , 9.0)
}
print(Store)