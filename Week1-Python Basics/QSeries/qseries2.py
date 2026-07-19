# 1.
def count_case(count_str):
    ''' Count upper and lower case characters '''
    upper=[]
    lower=[]
    upper_count=0
    lower_count=0
    for ch in count_str:
        if ch==ch.upper():
            upper_count+=1
            upper.append(ch)
        if ch==ch.lower():
            lower_count+=1
            lower.append(ch)
    
    print("Upper case - ",upper)
    print("Upper Count: ",upper_count)
    print("Lower Case - ",lower)
    print("Lower Count: ",lower_count)

count_case('The Quick Brown fox')

# 2.
def hyphen_string(hyphen_str):
    ''' Sort the dash seperated string '''
    print('Given: ',hyphen_str)
    hyphen_list=hyphen_str.split('-')
    print('Expected: ','-'.join(sorted(hyphen_list)))

hyphen_string('yellow-green-blue')

def sort_list(tuple_list):
    ''' 4. Sort the list of tuples '''
    print(sorted(tuple_list,key=lambda x:x[1]))

sort_list([('English', 88), ('Science', 90), ('Maths', 97), ('Social sciences', 82)])

# 5. Lambda to find intersection of 2 lists 
list1=set([1, 2, 3, 5, 7, 8, 9, 10])
list2=set([1, 2, 4, 8, 9])

# 6. To filter strings starting with vowels
vowels=['a','e','i','o','u']
str_list=[]

def create_list():
    ''' Create a list of strings entered by user '''
    count=0
    while count<5:
        input_string=(input('Enter string: '))
        str_list.append(input_string)
        count+=1
    print(str_list)

create_list()

v_list=list(filter(lambda v:v.startswith('a'),str_list))
print(v_list)

# 7.Min and max value of second value of tuples 
tup_list=[('V', 62), ('VI', 68), ('VII', 72), ('VIII', 70), ('IX', 74), ('X', 65)]
max_value=max(map((lambda x:x[1]),tup_list))
min_value=min(map(lambda x:x[1],tup_list))
print('Max value:',max_value,'Min value:',min_value)

# 8. Remove specific elements from the list 
original_list=['orange', 'red', 'green', 'blue', 'white', 'black']
remove_list=['orange','black']
for i in original_list:
    if i in remove_list:
        original_list.remove(i)

print(original_list)