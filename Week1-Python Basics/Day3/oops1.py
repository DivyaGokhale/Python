''' Encapsulation '''
class Account:
    def __init__(self,balance):
        self.__balance=balance #  private variable - prefix __(strong private), (_weak private)
    
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount

    def withdraw(self,amount):
        if 0<amount<=self.__balance:
            self.__balance-=amount

    def get_balance(self):
        return self.__balance

acc1=Account(1000)
acc1.type='Savings'
print(acc1.type)
del acc1.type 
print(acc1.get_balance())
acc1.deposit(500)
acc1.withdraw(300)
print(acc1.get_balance())


''' Single Inheritance '''
class Vehicle:
    def __init__(self,model,year,color):
        self.model=model
        self.year=year
        self.color=color

    def get_details(self):
        print(f"Vehicle:{self.model}, Year: {self.year} , Color: {self.color}")

vehicle=Vehicle('i10',2012,'red')
vehicle.get_details()

class Two_wheeler(Vehicle):
    def __init__(self,model,year,color,battery):
        super().__init__(model,year,color)
        self.battery=battery

    def get_details(self):
        print(f"{super().get_details()} has {self.battery} battery capacity")

        
access=Two_wheeler('access125',2022,'blue',125)
access.get_details()


''' Method Overloading - '''
class Mul:
    def mul(a,b):
        return a*b

    def mul(a,b,c):
        print(a*b*c)

''' True Method Overloading not supported - '''
Mul.mul(2,3) # gives error(missing argument) as it overloads the function definition 
Mul.mul(2,3,4)
