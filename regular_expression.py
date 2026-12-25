#Regular Expressions(Regex)
#It is a sequence of characters used to search, validate and extract specific pattern from a string
#Eg: Registration form: 10 digits number, email formatting, password has upper case, lower case, special chars, numericals, 8 letters minimum
# import re 
# text = "My phone no is 1234567890"
# pattern = r"d/{10}"
# result = re.search(pattern, text)
# if result:
#     print("Phone no found")
# else:
#     print("Phone no not found")
#Why do we need RE?
#1. For Proper validation, 2.Only upper case letters , 3. email like patterns
#Python re modules: python provides built-in modules called "re", import re, there are many functions here, 1. re.match()-> it checks for a match at the beginning of the string 
#2. re.search()-> it finds the first matching pattern anywhere in the string
#3. re.findall()->returns all the matching occurences 
#4. re.sub()-> replaces matching patterns 
#5.re.split()->Splits a string based on pattern
#6.re.fullmatch()-> it checks whether entire string matches the pattern
# import re #re.match
# text = "Python is easy"
# result = re.match("easy", text)
# if result:
#     print("Match found")
# else:
#     print("Match not found")
#re.search()-->
# import re
# text = "Language Python is easy"
# result = re.search("Python", text)
# if result:
#     print("Match Found")
#     print(result.group())
# else:
#     print("Match not found")
#re.find()-->
# import re
# text = "My numbers are 123, 456, 789"
# result = re.findall(r"\d+", text)
# print(result)
# import re
# text = "My mobile no is 1234567890"
# result = re.sub(r"\d", "*", text)
# print(result)
# import re
# text = "Python is easy. Python is powerful"
# result = re.sub("Python", "Java", text)
# print(result)
#split()->It splits based on a pattern
# import re
# text ="Python, Java;C++: HTML" 
# result = re.split(r"[,:;]", text)
# print(result)
#Character classes- it defines specific categories of characters like \d- Any digit between 0-9, \D- any non-digit (A,B,C), \w- word characters(letters, special characters, digits) like python_123
#\W- non-word characters(@,#,$,!),\s- white spaces(space, tab, new line), \S- non-white spaces (Python), \d+ -->combining numbers into single number like 123-->1

# import re
# text = "Python123"
# print(re.findall(r"\d", text))
# print(re.findall(r"\D", text))
# print(re.findall(r"\w", text))


############################################################################################################################


# import re
# text="My ID is AB123CD456"
# result=re.findall(r"\d+",text)

# print(result)