
##REGULAR EXPRESSION
# #Extract all numbers
# import re
# text = "Python 123 Java 456 C++ 789"
# result = re.findall(r"\d+", text)
# print(result)

# #Extract Vowels
# res = re.findall(r"[aeiouAEIOU]", text)
# print(res)

#Removing Special Characters
# import re
# text = "Hello@Python!@#$123"
# result = re.sub(r"[^a-zA-Z0-9]","", text)
# print(result)

##number verification
# import re
# mobile= input("enter mobine number")
# pattern= r"[6-9]\d{9}"
# if re.fullmatch(pattern,mobile):
#     print("valid number")
# else:
#     print("not valid")

##email verification

# import re
# email=input("enter email")
# pattern=r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]{2,}"
# if re.fullmatch(pattern,email):
#     print("valid")
# else:
#     print("invalid")





#############  FILE HANDLING  #########################

# FILE=open("data.txt","mode")

# r = read a File#
# w = write into file (overwrites the file)
# a = append content to a file
# x = create a new file
# r+ = read and write
# b= binary mode
# 

# file=open("21-12-26.py","x")

# file=open("data.txt","r")

# content=file.read()
# print(content)
# file.close()


## writing ti the file

# file=open("data.txt","w")
# file.write("hi rishik\n")
# file.write("\nhikk ")

# file.close()


