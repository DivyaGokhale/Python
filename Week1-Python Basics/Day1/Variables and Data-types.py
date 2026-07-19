from datetime import datetime

''' Global variable '''
x='Hello'

def print_bye():
    x='Bye' # creates new variable x in local scope 
    a='Hi'
    print(x)

def change_global_value():
    global x
    x='Hello World' # modifies the value of global variable instead of creating new variable

print(x) # prints Hello World - global variable's value 
print_bye() # prints Bye - local variable's value 
# print(a) - NameError because trying to print local variable 

''' Non-local variables '''
def counter():
    num=0
    def incrementer():
        nonlocal num # if variable is not nonlocal, it will raise UnboundLocalError 
        num+=1
        return num
    return incrementer

c=counter()
print(c())
print(c())

'''strptime - to convert string date to datetime format'''
date='20260624113844'
print(datetime.strptime(date,'%Y%m%d%H%M%S'))


'''isinstance() - To check the data type of a numeric data type'''
num1=12
num2=12.3
num3=13.0

if isinstance(num2,int):
    print(f"{num2} is an integer")
else:
    print("Not an integer")

if isinstance(num1,float):
    print(f"{num1} is a floating point number")
else:
    print("Not a floating point number")


'''type()'''
print(f"{type(num1)},{type(num2)}")

'''isinteger()'''
print(num1.is_integer())

'''To check type of value'''
def find_whole_nums(val):
    if isinstance(val,float) and val.is_integer():
        print(f"{val} has a whole value after decimal") 
    elif isinstance(val,int):
        print(f"{val} is a integer") 
    else:
        print(f"{val} has fractional parts")

inp=input("Enter your choice : ")

while(inp!=0):
    find_whole_nums(inp)
    break

'''Strict Type Checking'''
values=[20.0,33.67,44.00,80.0]

integers=[i for i in values if int(i)==i]
using_mod=[j for j in values if j%1==0]
print(integers)
print(using_mod)
