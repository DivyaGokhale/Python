name='He said "My name is Harry" ' #enclosed in single quotes
print(name)
name="He said \"My name is Harry\" " #using backslash
print(name)

''' Multi-line String '''
multi_line='''Hello
Welcome to the office
See you '''
print(multi_line)

for char in name:
    print(char)

''' Converts string to list '''
print(multi_line.split(','))
print(name.split(','))

print(name[:]) #prints entire list
print(name[-1:-3]) # last 3 elements in reverse order
print(name[0:4])   # 0-3
print(name[::-1])  # reversed list
print(name[:-4])   # 4th last element

''' count() method - to count number of occurences '''
count_string='The work is to be done.I will Work to do the work'
print('\'work count\' : ',count_string.count('work')) #lowercase
print(count_string.count('Work')) #capital case
print(count_string.lower().count('work')) # to handle case-sensitivity
print(count_string.count('to',0,40)) # between 0-40 index
print(count_string.count('to',20))   # from 20th index

dash_string='555-123-4567'
print('Dash Count : ',dash_string.count('-',0,20))


''' Encoding '''
encode_string='Hello World'
print(encode_string.encode('utf-8'))
char_string="String~ with different` characters and emoji🎉"
print(char_string.encode('utf-8'))


''' Capitalization '''
cap_string="the quick brown fox jumps over the lazy dog"
print(cap_string.title()) # first letter of each word
print(cap_string.capitalize()) # first letter of only first word

''' .title() working '''
cap_string2=cap_string.split()
result=''
for i in cap_string2:
    result+=i.capitalize() + " "

print(result)


''' To find longest occuring character '''
str='aabbcdaaaaabbbccccccccccbc'

count=1
maxcount=0
i=1
char=''

while i<len(str):
    if str[i]==str[i-1]:
        count+=1
        char=str[i]
    else:
        count=1
    maxcount=max(count,maxcount)
    i+=1

print(char,' occurs ',maxcount,' times')


