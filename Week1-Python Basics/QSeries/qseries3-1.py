from dataclasses import dataclass
from datetime import datetime,timedelta
# 1.
@dataclass
class Student:
    def __init__(self,student_id,student_name):
        self.student_id=student_id
        self.student_name=student_name
        '''
        self.student_id:int=student_id
        self.student_name:str=student_name
        '''

    def get_details(self):
        print(f"Student's ID: {self.student_id}")
        print(f"Student's name: {self.student_name}")

    # Added attribute student_class
    def add_class(self,student_class):
        self.student_class=student_class
        print(f'Student\'s Class: {student_class}')

stud1=Student(101,'Divya')
stud1.get_details()
stud1.add_class('Python')

# 2.
class Restaurant:
    def __init__(self):
        self.menu_items=[]
        self.book_table={1:'Avaiable',2:'Not Available',3:'Available',4:'Available',5:'Available'}
        self.customer_orders=[]

    def add_items_to_menu(self):
            while True:
                item=input('\nEnter item to add to menu: ')
                if item=='exit':
                    break
                self.menu_items.append(item)
                
    def print_menu(self):
        for i in self.menu_items:
            print(i)

    def print_table_reservations(self):
        ''' Show the status of tables '''
        for key,value in self.book_table.items():
            print(f"Table{key}:{value}")

    def book_tables(self):
        ''' Book the table number specified '''
        table_num=int(input('\nEnter the number of the table you want to book: '))
        if self.book_table[table_num]=='not available':
            print('Booked by another person\n')
        else:
            print('Booking the table for you.... ')
            print(f'Table {table_num} booked\n ')
            self.book_table[table_num]='not available'

    def customer_order(self):
            ''' Take order from customer '''
            while True:
                item=input('Enter item to order: ')
                if item=='exit':
                    break
                self.customer_orders.append(item)

    def print_customer_order(self):
        ''' Show the ordered items '''
        print('\nYou ordered: ')
        for item in range(0,len(self.customer_orders)):
            print(f"Item {item+1}: {self.customer_orders[item]}")


res1=Restaurant()
res1.add_items_to_menu()
res1.print_menu()
res1.print_table_reservations()
res1.book_tables()
res1.customer_order()
res1.print_customer_order()

# 3. 
class Person:
    def __init__(self,name,country,dob):
        self.name=name
        self.country=country
        self.dob=dob

    def find_age(self):
        ''' Find the age of person from the person's date of birth '''
        today=datetime.today()
        diff=today-self.dob
        print(f'{self.name}\'s age is: ',diff.days//365)
        
person1=Person('Divya','India',datetime(2004,9,28))
person1.find_age()





