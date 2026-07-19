from pathlib import Path
file_path='C:\Users\DivyaGokhale\Documents\Joining Forms\Divyaa.jpg'

''' Creates file '''
with open('my_text_created.txt','x',encoding='utf-8') as f:
    f.write('Hello Developers')

''' Reading '''
with open('my_file.txt','r',encoding='utf-8') as f:
    contents=f.read()
    print(contents)

    ''' To read line by line '''
    for line in f:
        print(line.strip())

    ''' Read as list of lines '''
    for lines in f:
        print(f.readlines())

''' Writing '''
# overwrites the existing content
with open('my_file.txt','w',encoding='utf-8') as f:
    f.writelines(['First line\n','Second Line\n']) # writes multiple lines

# adds content at the end of existing content
with open('my_file.txt','a',encoding='utf-8') as f:
    f.write('Good evening')

''' Error Handling '''
try:
    with open('file1.txt','r') as f:
        print(f.read())
except FileNotFoundError as e:
    print(e)

# for binary files  
with open(file_path,'rb') as binary:
    print(binary.read())
