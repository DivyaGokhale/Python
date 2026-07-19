#import numpy as np

cities=['Mumbai','Panaji','Jaipur']
states=['Maharashtra','Goa','Rajasthan']

for index,city in enumerate(cities,start=1):
    print(f"{index}:{city}")

for i in range(len(cities)):
    print(f"{i}:{cities[i]}")

for city,state in zip(states,cities):
    print(f"{city} is capital of {state}")

'''
array=np.array([10,20,30,40])
for index,value in np.ndenumerate(array):
    print(f"{index}:{value}")
'''
indexed_array=[f'{state}:{city}' for state,city in zip(states,cities)]
print(indexed_array)