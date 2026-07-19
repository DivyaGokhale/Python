from functools import reduce

print((lambda x:x**2)(3))

print((lambda x,y=3,z=0 :x+y+z)(5,6,7))

list1=[1,2,3,4,5,6]

''' map '''
mapped_list=list(map(lambda x:x*x,list1))
print(mapped_list)

country_list=['India','Italy','Indonesia','Japan']
count_mapped=list(map(lambda x:len(x),country_list))
print(count_mapped)

''' filter '''
filtered_list=list(filter(lambda y:y%2==0,list1))
print(filtered_list)

filtered_countries=list(filter(lambda c:c.startswith('I'),country_list))
print(filtered_countries)

''' reduce '''
reduced_list=reduce(lambda x,y:x+y,list1)
print('Reduced List: ',reduced_list)

''' Applying lambda function as key '''
list2=[('Anjali',50),('Divya',21),('Shriya',28)]
sorted_list=list(sorted(list2,key=lambda age:age[1])) # Sort by 2nd element of each entry(age)
print(sorted_list)
sorted_names=list(sorted(list2,key=lambda a:a[0])) # Sort by 1st element(name)
print(sorted_names)

''' Using lambda function in normal function '''
def n_times(n):
    return lambda x:x*n # to calculate 'n' times of number

double=n_times(2)
triple=n_times(3)

print(double(5))
print(triple(6))

''' To sort tuples as per their 2nd value '''
tup=[(1,4),(3,5),(1,2),(5,3)]
print(list(sorted(tup,key=lambda x:x[1])))

''' Practice'''

''' To convert list of integers to list of strings '''
int_list=[1,2,3,4]
print(list(map(lambda x:str(x),int_list)))

''' Multiplication of integers in list '''
print(reduce(lambda x,y:x*y,int_list))

# to find element-wise sum
first=[1,4,5]
second=[4,5,6]
print(list(map(lambda a,b:a+b,first,second)))

# to find palindrome strings from a list of strings
palindromes=['ana','madam','radar','abcd','tree']
print(list(filter(lambda a:a==a[::-1],palindromes)))