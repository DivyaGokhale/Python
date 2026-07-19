''' Abstract Class '''

from abc import ABC,abstractmethod

class Employee(ABC):
    @abstractmethod
    def kra(self):
        pass

class Developer(Employee):
    def __init__(self,responsibility=None):
        if responsibility is None:
            responsibility=[]
        self.responsibility=responsibility

    def kra(self):
        ''' Print the key responsibility areas of the role '''
        print('Developer has kras:') 
        for i in self.responsibility:
            print(i)

manager1=Developer(['Coding','Testing','Evaluation'])
manager1.kra()
