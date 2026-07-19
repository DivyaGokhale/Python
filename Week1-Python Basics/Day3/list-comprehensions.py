''' First letter of each element '''
first_letters=['apple','grape','banana','orange']
print([x[0] for x in first_letters])
#print(list(map(lambda x:x[0],first_letters))) - alternate way

print([i for i in range(1,52) if i%3==0 and i%5==0])

''' Consonants from string '''
vow_cons="Vowels and consonants"
print([l for l in vow_cons if l not in ['a','e','i','o','u']])

''' To create pairs of elements from 2 lists '''

odd_squares=[1,2,3,4,5,6,7,8]
print([x*x for x in odd_squares if x%2!=0])

''' To count number of occurences of each element '''
count_freq=['a','b','c','a','c','d']
count_list=[count_freq.count(x) for x in count_freq]
print(count_list)
print(dict(zip(count_freq,count_list)))

