product={
    'name':'Laptop',
    'brand':'Dell',
    'price':50000,
    'is_available':True
}

for key in product:
    print(key)

for value in product.values():
    print(value)

for key,value in product.items():
    print(f"{key}:{value}")

product['rating']=4

print(product)

print(product['name'])
print(product.get('price'))  # Better than product['price']

''' Delete last key-value pair'''
product.popitem()

''' Deletes specified key-value '''
del product['is_available']
print(product)

''' Removes all elements from dictionary '''
product.clear()

''' User creation and deletion using dictionary '''
users={}


''' Adding an user'''
def add_user(user_id,name,age):
    users[user_id]={
        'name':name,
        'age':age
    }

add_user('101','Divya','22')
add_user('102','Shriya','23')
add_user('103','Priya','24')


print(users)


''' Deleting the user '''
def delete_user(user_id):
    if user_id in users:
        del users[user_id]

delete_user('101')
print(users)

''' Showing user's details'''
def get_user(user_id):
    if user_id in users:
        print(users.get(user_id))
    
get_user('103')

''' To update the user details '''
def update_user(user_id,**kwargs):
    if user_id in users:
        users[user_id].update(kwargs)

update_user('103',age='25',name='Neha')
get_user('103')

response={
    'user':{
        'profile':{
            'name':'Rajiv'
        }
    }
}

print(response['user']['profile']['name'])