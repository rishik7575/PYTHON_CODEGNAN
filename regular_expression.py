#  Regular Expressions(Regex)



##it is a sequence of characters used to search,validation and extract specific pattern from a string





# import re
# text = "my phone number is 9876543210"
# pattern = r"\d{10}"                                ##here we are creating a pattern as 10 digits   ### r " " is starting of regular expression
# result= re.search(pattern, text)
# if result:              
#     print("phone number found",result )
# else:
#     print("phone number found")



##why do we need regular expression?
# ---->for proper validation  
#  Python modules
# python provieds built in modules called "re"  
#  import re

#  re.match()  --> it checks for a match at the biginning of a string
#  re.search() --> findes the first matting pattern any where in the string
#  re.find()   --> returns all the matching occurances 
#  re.sub()    --> replaces matching patterns 
#  re.split()  --> splits a string based on pattern
#  re.fullmatch() --> it checks weather entire string matches the pattern


# import re
# text= "python is easy"
# result =re.match("python",text)
# if result:
#     print("match")
# else:
#     print("not match")    


# import re
# text= "python is easy"
# result =re.search("is",text)
# if result:
#     print("match")
# else:
#     print("not match")    


# import re
# text= "there are few numbers 101,102,222,3,3,4"
# result =re.findall(r"\d+",text)   
# print(result) 


import re

text= "the number is 9876543211"
result =re.sub(r"\d","*",text)   
print(result) 
