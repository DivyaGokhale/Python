''' Method types'''
class Student:
    division='A'

    @staticmethod
    def product(a,b):
        print(a*b)

    @classmethod
    def change_division(cls,div):
        cls.division=div

    # instance method
    def get_division(self):
        print(self.division)

s1=Student()
s1.get_division()
s1.change_division('C')
s1.get_division()
Student.product(2,4)
