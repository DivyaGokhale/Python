''' __repr__ : representation for developers
__str__ : user-friendly format'''

class Dunder(tuple):
    ''' # automatically called after new object is created using __new__ 
    initializes instance attributes with initial values '''
    def __init__(self,tuple): 
         self.tuple=tuple
    def __str__(self):
        return f'{super().__str__()}'
    def __repr__(self):
        return f'{super().__repr__()}'
    
d1=Dunder((1,2,3))
print(d1.__str__())
print(d1.__repr__())
print(format(d1))

''' dir() '''
print(dir(d1)) # available methods
dict1={}
dict2={}
print(dir(dict1))
list1=[1,2,3,4]
print(dir(list1))

''' __eq__ and __ne__ - check equality by is operator 
returns True/False or NotImplemented if objects cannot be compared '''
print(dict1.__eq__(dict2))

''' __bool__ '''
print(bool(d1)) # tuple with elements
print(bool(dict1))  #empty dictionary

print((2).__add__(3))
print((3).__pow__(3))
print((25).__truediv__(5))
