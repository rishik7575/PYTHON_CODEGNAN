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



try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print(a / b)

except (ValueError, ZeroDivisionError) as e:
    print("Something went wrong")
    print("Exception:", e)
    print("Exception Type:", type(e).__name__)
