import sys

''' Empty Set '''
ids=set()  # ids={} creates empty dictionary not set

print(type(ids))

''' Add single element '''
ids.add(100)
ids.add(101)

''' Add multiple elements'''
ids.update([104,105,110,120,124,125])

for id in ids:
    print(id)

''' To remove specified element '''
ids.remove(100) 

''' Used to remove element if we dont know it exists or not without causing error '''
ids.discard(200)

''' To remove multiple elements '''
ids-={120,124} 

''' Removes aritrary element'''
print(ids.pop())
print(ids)

''' Mathematical Operations'''
set1={1,3,4,5,7,8,9}
set2={2,4,5,6,8}
set3={4,5,6}

print(set1 | set2)
print(set1.union(set2))

print(set1 & set2)
print(set1.intersection(set2))

print(set1-set2)
print(set1.difference(set2))

print(set1^set2)
print(set1.symmetric_difference(set2))

''' issubset() : If the set is present in another set - returns True '''
print(set2>=set3) # set3.subset(set2)

''' issuperset() : If the set contains another set - returns True '''
print(set3<=set2)  # set2.superset(set3)

''' Frozen sets - Immutable sets '''
frozen_set=frozenset(['Divya','Anushka','Atharva'])
#frozen_set.add('ABC') # Does not allow to add 

cities={'Nagpur','Nashik','Mumbai','Pune','Thane'}

''' Set Comprehension '''
city_n_set={city for city in cities if city.startswith('N')}
print(city_n_set)

'''
 for city in list(cities):  - # set is converted to list to avoid modifying it during iterating
    if city.startswith('N'):
        cities.discard(city)
'''

city_e_set={city for city in cities if city.endswith('e')}
print(city_e_set)


empty_set=set()
''' To check if set is empty or not - bool() - returns boolean value of object passed to it '''
print(bool(cities))
print(bool(empty_set))

print(sys.getsizeof(cities)) #dictionary size - highest

city_tup=('Nagpur','Nashik','Mumbai','Pune','Thane')
print(sys.getsizeof(city_tup)) #tuple size - lowest

city_list=cities=['Nagpur','Nashik','Mumbai','Pune','Thane']
print(sys.getsizeof(city_list)) #list size - moderate

