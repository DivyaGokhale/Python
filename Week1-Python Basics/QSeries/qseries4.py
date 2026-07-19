import os 
import datetime

#1.Print day of the week
given_date=datetime.datetime(2026,7,14)
print(given_date.strftime('%A'))

#2.
def value_error():
    ''' Raise a value error if invalid number is entered '''
    try:
        value=int(input('Enter a number: '))
    except ValueError:
        print('Not a valid integer')
    else:
        print('Value: ',value)

value_error()

#3. IndexError
index_list=[1,2,3,4,5,6]
index=int(input('Enter index: '))
try:
    index=int(input('Enter index: '))
    print('Number at index ',index,' is ',index_list[index])
    index_list.remove(index_list[index])
    print('Number at index ',index,'is removed')
except IndexError as ie:
    print(ie)
else:
    print(index_list)

'''   
if index<0:
    raise IndexError('Index out of range ')
'''

# 4.Read a file line by line and store it into array 
with open('fileops.txt','r') as f:
    arr1=f.readlines()
    print(arr1)

# 5. To write a list to a file 
file_list=[2,4,5,6,7,8,'A',(2,3)]
with open('fileops.txt','a') as f:
    f.write(str(file_list))

# 6. 
path='C:/Users'
print(os.listdir(path))
file=[f for f in os.listdir(path) if os.path.isfile(os.path.join(path,f))]
print(file)

# 7. Create a file,write contents and rename it 
with open('new_file.txt','x') as f:
    f.write('This is file creation demonstration\n')
    f.write('File handling question\'s solution')

os.rename('new_file.txt','renamed.txt')
