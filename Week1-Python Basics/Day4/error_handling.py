''' Value error '''
try:
    ip=int(input('Enter a number : '))
except ValueError as e: # exception as object 
    print(e)
else:
    print('No error')


''' Index Error '''
try:
    list1=[1,2,'A','B',True]
    print(list1[5])
except IndexError:
   print('Index out of range')
#except Exception as e:
    #print(e)
else:
    print('Valid index')
finally: # used for closing files
    print('This executes whether exception occurs or not')

''' Raising an error '''
age=int(input('Enter age'))
if age<0:
    raise ValueError('Age cannot be negative')

''' Custom Exception '''
class Empid(Exception):
    pass

empid=input('Enter employee id : ')
if empid=="":
    raise Empid('Invalid Empid')

