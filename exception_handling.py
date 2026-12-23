#try
# except
# else
# finally

# understnading try block
# a=10
# b=0
# try:
#     result=a/b
#     print(result)
# except:
#     print("divisible by zero is not possible")
# print("end of program")        


# exception handling
#  exception is an error that occurs during the excution of program and interrupts its normal flow
#  it is a mechanism in python that allows us to handle errors and continue  

# a=10
# b=0
# try:
#     result=a/b
#     print(result)
# except:
#     print("program completed")
# print("program completed")


# types of exceptions

#  1. zero division error
#  2. Value error
#  3. typr error
#  4. index error
#  5. key error
#  6. name error
#  7. attribute error
#8. recurssion error



# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))

#     print(a / b)

# except (ValueError, ZeroDivisionError) as e:
#     print("Something went wrong")
#     print("Exception:", e)
#     print("Exception Type:", type(e).__name__)


#Exception Handling:
#it is a mechanism in python that allows us to handle errors and continue execution of program without crashing it.
#try
#except
#else
#finally

#understanding try and except
#try block:
#try block contains the code that might generate an exception 
#Except block:
#Except block contains the code that executes when an exception occurs in try block

# a = 10
# b = 2
# try:
#     result = a / b #10/0
#     print(result)
# except:
#     print("Program completed")
#     print("Division is not possible")
#1. Zero Divison Error:
#occurs when a number is divided by zero
# a = 10
# b = 0
# print(a/b)
#2. Value Error:
#occurs when function receives a value of the data type but an inappropriate value 
# num = int("hello")
# print(num)
#3. Type Error:
#occurs when operation or function is applied to an inappropriate data type.
# a = 10
# b = "Python"
# print(a + b)
#4. Index Error:
#occurs when we try to access index which is out of range 
# nums = [10,20,30]
# print(nums[3])
#5. Key error:
# student = {
#     "name" : "Siri",
#     "Age" : 22
# }
# print(student["salary"])
#6. name error:
#occurs when we try to access a variable which is not defined 
# print(age)
#7. Attribute error:
#occurs when we try to access an attribute or method that object doesn't have 
# num = 10
# num.append(20)
#8. Recursion error:
#occurs when recursion function exceeds recursion depth 
# def display():
#     display()
# display()

