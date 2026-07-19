from collections import Counter

count_list=['A','D','B','A','B','B','C','D']
print(Counter(count_list))

print(Counter({'A':2,'B':'3','C':3}))


''' To add counts from 2 lists and compare '''
list1=[1,1,2,3,4,1,4,3,2]
list2=[1,2,3,4,3,3,2,4]

count_add=Counter(list1)+Counter(list2)

print('Frequency of 1 combined ',count_add[1])

''' If an element is not present,Counter returns 0 value '''
print('For missing element: ',count_add[5])


color_counter=Counter({'red':2,'green':1,'pink':5})
''' To update the count of elements,add elements '''
color_counter.update({'purple':4,'red':2})
print(color_counter)