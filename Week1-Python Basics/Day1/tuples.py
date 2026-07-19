tuple1=(1,2,3)

''' comma is required for tuple with single element otherwise it is treated as a single integer '''
single_tup=(1,)

''' Unpacking of elements '''
x,y,z=tuple1
print(x)
print(y)
print(z)

first,*remaining=(1,2,3,4,5)
print(first)
print(remaining)


first_num,*middle,last_num=(1,2,3,4,5)
print(first_num)
print(middle)
print(last_num)

a,b=5,10
a,b=b,a
print(a,b)

