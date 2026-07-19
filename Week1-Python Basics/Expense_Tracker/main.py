import json
import os

class Expense:
    ''' For single Expense '''
    def __init__(self,amount,category,description):
        self.amount=amount
        self.category=category
        self.description=description

class Expense_Tracker():
    def __init__(self):
        self.expenses=[]
        #self.load_expenses()
    
    def add_expense(self):
        ''' Adds expenses to the list '''
        try:
            amount=float(input('Enter the amount: '))
            category=input('Enter the category: ')
            description=input('Enter the expense details: ')
    

            expense={
            'amount':amount,
            'category':category,
            'description':description
                    }

            ''' List stores dictionaries of expense records '''
            self.expenses.append(expense)

            print('Expense added ')

        except ValueError:
            print('Invalid Amount')
        
    def load_expenses(self):
        ''' It loads the existing expenses recorded '''
        if os.path.exists('expenses.json'):
            with open('expenses.json','r') as f:
                expenses=json.load(f)

    def save_expense(self):
        ''' Saves the expenses to json file '''
        if os.path.exists('expenses.json'):
            with open('expenses.json','w') as f:
                json.dump(self.expenses,f,indent=4)

    def view_expense(self):
        ''' Shows the expenses from the file '''
        self.load_expenses()
        
        '''
        if not self.expenses:
            print('No expenses found ')
            return
        '''

        with open('expenses.json','r') as f:
            print(f.read())
    

        '''
        for expense in self.expenses:
            print(f'Amount: {expense['amount']}')
            print(f'Category: {expense['category']}')
            print(f'Description: {expense['description']}\n')
        '''
    def view_by_category(self):
        ''' Shows category wise expenses '''
        if not self.expenses:
            print('No expenses found')
            return 
        
        search_category=input('Enter category you want to view ')
        for expense in self.expenses:
            if expense['category']==search_category:
                print(f'{expense['amount']}')
                print(f'{expense['description']}\n')


    def delete_by_category(self):
        ''' Deletes the expense of specified category '''
        if not self.expenses:
            print('No expenses found ')
            return

        delete_category=input('Enter the category to delete: ')
        for expense in self.expenses:
            if expense['category']==delete_category:
                self.expenses.remove(expense)
        

exp1=Expense_Tracker()
choice=''
while True:
    print('Menu: ')
    print('Enter a for Adding Expenses: ')
    print('Enter v for Viewing Expenses: ')
    print('Enter vbc to search expenses by category')
    print('Enter d for Deleting Expense')
    print('Enter e to exit\n')
    choice=input('Enter choice : ')

    if choice=='a':
        exp1.add_expense()
        exp1.save_expense() 

    elif choice=='v':
        exp1.view_expense()
    
    elif choice=='vbc':
        exp1.view_by_category()

    elif choice=='d':
        exp1.delete_by_category()
        exp1.save_expense()

    elif choice=='e':
        break

    else:
        print('Invalid Choice')
        break

