# 1.Count occurences : mark $ at all occurences after first occurence '''
string='restart'
character=input("Enter character : ")

first_occur=string.find(character)
print(first_occur)
new_string=''

for char in string:
    if char==string[first_occur]:
        continue
    elif char==character:
        new_string=string.replace(character,'$')


print(new_string)

# 2.
odd_string='Apples'
odd_list=list(odd_string)
print(odd_list)
removed_list=[]
ch=0

while ch<len(odd_list):
    removed_list=[i for i in odd_list if ch%2==0]
    ch+=1
    
print(removed_list)

# 3.
string2='The work is done'
print(string2.split(' '))


# 4.
str1='notes'
str2='stone'

def is_anagram(str1,str2):
    if(sorted(str1)==sorted(str2)):
        return True
    else:
        return False

print(is_anagram(str1,str2))

# 5. Rotate k steps 
rotate_list=[1,2,3,4,5,6,7]  
n=len(rotate_list)

def swap(a,b):
    temp=a
    a=b
    b=temp

def reverse(start,end,list):
    while(start<end):
        swap(list[start],list[end])
        start+=1
        end-=1

def rotate(k):
    reverse(0,k,rotate_list)
    reverse(k,n-1,rotate_list)
    reverse(0,k,rotate_list)

print(rotate_list)

# 6.
dict1={'1':10,'2':20}
dict2={'3':30,'4':40}
dict3={'5':50,'6':60}

expected_keys=list(dict1.keys())+list(dict2.keys())+list(dict3.keys()) #list of all keys
print(expected_keys)
expected_values=list(dict1.values())+list(dict2.values())+list(dict3.values()) #list of all values
print(expected_values)

combined_dict=dict(zip(expected_keys,expected_values)) #combined 2 lists using zip and converted to dictionary
print(combined_dict)

# 7.
list1=[i for i in range(1,16)]  # [1,..15]
print(list1)

list2=[x*x for x in list1] # [squares of 1 to 15]

dict1=dict([x for x in zip(list1,list2)]) # combined 2 lists and zipped to create a dictionary
print(dict1)
    
# 8.
list1=['A','B','C','D']
list2=[1,2,3,4]
print(dict(zip(list1,list2)))

# 9.
d1={'a':100,'b':200,'c':300}
d2={'a':300,'b':200,'c':400}

d1_keys=list(d1.keys())
d2_keys=list(d2.keys())
print(d1_keys)
print(d2_keys)
l1=list(d1.values())
l2=list(d2.values())
d_added=[]

for i in range(len(d1_keys)):
    for j in range(len(d2_keys)):
        if i==j:
            d_added.append(l1[i]+l2[j])
        #else:
            #d_added.append()

print(d_added)

#final_dict=dict(zip(d_keys,d_added))
#print(final_dict)
