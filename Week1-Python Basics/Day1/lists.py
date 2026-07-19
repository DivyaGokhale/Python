list1=[]

''' Using list constructor '''
color_list=list(('Red','Green','Blue''Red'))

''' Add one element at a time '''
list1.append(1)
print(list1)

''' Add multiple elements at a time '''
list1.extend([2,3,4,1])
print(list1)

''' Add a list to the existing list as an element '''
list1.append([3,6])
print(list1)

''' Remove specific element '''
list1.remove(2)
print(list1)

''' Remove Element at specified index'''
list1.pop(1)
print(list1)

''' Insert element at specified position '''
list1.insert(3,'ABC')
print(list1)

print(list1.count(1))

print(list1.index(1))

print(len(list1))

list_of_tuples=[(1,2,3),(4,5,6),(7,8,9)]
for item1,item2,item3 in list_of_tuples:
    print(item1,item2,item3)

''' To remove nan values from list
nan==nan returns False
 '''
nan_list=['A','B','C',float('nan')]
for i in nan_list:
    if i!=i:
        nan_list.remove(i)

print(nan_list)


first_list=[1,2,4,6,8,9,11]
second_list=[1,3,5,7,9,11]


''' To find unmatching elements from both lists '''
unmatched1=list(set(first_list)-set(second_list))
print("Unmatched1:",unmatched1)
unmatched2=list(set(second_list)-set(first_list))
print("Unmatched2",unmatched2)

print(unmatched1+unmatched2)

''' To find matching elements in both lists '''
for i in first_list:
    for j in second_list:
        if i==j:
            print(i)

unmatched1=[x for x in first_list if x not in second_list]
print(unmatched1)

''' To check list is empty '''
empty_list=[]
print(bool(empty_list))

