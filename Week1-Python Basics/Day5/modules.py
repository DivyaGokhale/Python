''' Built-in modules '''
import sys
from pympler import asizeof
import os
from pathlib import Path
import json
from datetime import datetime,timedelta

'''
# print(sys.builtin_module_names)

'''  '''
print(os.getcwd())
os.mkdir('os_demo')
os.rename('old_text.txt','new_text.txt')
# os.remove('remove.txt')
api_key=os.getenv('myapikey')
print(api_key)

'''  '''
file_path=Path('main.py')
print(file_path.name)
print(file_path.parent)
print(file_path.exists())
print(file_path.suffix)
'''

''' sys - pympler'''
size_list=[1,2,3,4,(1,2),'ABC']
print('Size of list container: ',sys.getsizeof(size_list),' bytes')
print('Size of elements in list + container: ',asizeof.asizeof(size_list),' bytes')

''' json '''
json_data={
    'name':'A',
    'id':100
    }

with open('new_text.txt','w') as f:
    json.dump(json_data,f,indent=4)

''' datetime '''
print(datetime.today())
print(datetime.now())
print(datetime.now().time())


''' To calculate age '''
dob=datetime(2004,7,2)
today=datetime.today()
age=today-dob
print(age//365)

'''To calculate execution time '''
start_time=datetime.now()
sum=0
for i in range(5000):
    sum+=i
end_time=datetime.now()
elapsed_time=end_time-start_time
print(elapsed_time)
print(elapsed_time.total_seconds())

