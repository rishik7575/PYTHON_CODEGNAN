
##if num divided by 3 print fuzz and if num divided by 5 print fuzz and if it is divided by both 3 and 5 orint number

# num=int(input("enter a number:"))
# if num%5==0 and num%3==0 :
#     print(num)
# elif num%3==0:
#     print("fuzz")
# elif num%5==0:
#     print("buzz")



##
# def calculate_power(a, b):
#     result=1
#     for i in range(b):                ##we r saying to loop the same condition as i in range of b means b times the loop runs
#         result=result*a 
#     print(result)        


# x=int(input("enter bas2e value: "))
# y=int(input("enter bas2e value: "))

# calculate_power(x, y)


######pint grestes of all given values using finction
# def find_largest(a, b, c):
#     if a>b and a>c:
#         print(a)
#     elif b>a and b>c:
#         print(b)
#     else:
#         print(c)


# x=int(input("enter value: "))
# y=int(input("enter value: "))
# z=int(input("enter value: "))

# find_largest(x,y,z)



###counting number of voels 

# def count_vowels(string):
#     a=0
#     for j in string:
#         if j in "aeiou":
#             a=a+1
#     print(a)    


# name=input("enter name")    
# count_vowels(name)    


###count nnon voels
# def count_vowels(string):
#     a=0
#     for j in string:
#         if j not in "aeiou":
#             a=a+1
#     print(a)    


# name=input("enter name")    
# count_vowels(name) 


##get 2nd largest 
# num=list(map(int,input("enter number").split()))
# num.sort()
# print(num[-2])


# def is_palindrome(name):
#     reverse=""
#     for i in name:
#         reverse=i+reverse
#     if name== reverse:
#         print("pallendrm")    
#     else :
#         print("not")


# names=input("enter name")        
# is_palindrome (names)