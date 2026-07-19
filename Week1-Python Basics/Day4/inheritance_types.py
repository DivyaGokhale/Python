''' Cooperative Multiple inheritance(industry practice) 
mro : method resolution order '''

class Mother:
    def __init__(self,mother_skill,**kwargs): # to pack extra keyword arguments into dictionary
        self.mother_skill=mother_skill
        super().__init__(**kwargs) # forward unused arguments to next class in mro

    def mother_skills(self):
        print(f'Mother\'s skill is {self.mother_skill}')

class Father:
    def __init__(self,father_skill,**kwargs):
        self.father_skill=father_skill
        super().__init__(**kwargs)


    def father_skills(self):
        print(f'Father\'s skill is {self.father_skill}')

class child(Mother,Father):
    def __init__(self,name,unique):
        self.name=name
        self.unique=unique
        # super().__init__(name) - mro - Mother,Father 
        super().__init__(
            mother_skill='Cooking', # Mother class receives and consumes it
            father_skill='Teaching' # Father class receives and consumes it
            #finally everthing is consumed and object.__init__() is left
        )
        #Mother.__init__(self,name,'Cooking')
        #Father.__init__(self,name,'Driving')

    def unique_skill(self):
        print(f'{self.name} has extra skill : {self.unique}')

c1=child('Divya','Coding')
c1.mother_skills()
c1.father_skills()
c1.unique_skill()
print(child.mro())
    
''' Multilevel Inheritance '''

class Employee:
    def __init__(self,role):
        self.role=role

class Developer(Employee):
    def __init__(self,role,dev_role):
        super().__init__(role)
        self.dev_role=dev_role

class Python(Developer):
    def __init__(self,role,dev_role,py_role):
        super().__init__(role,dev_role)
        self.py_role=py_role

    def roles(self):
        print('Employee role : ',self.role)
        print('Developer role : ',self.dev_role)
        print('Python Developer role : ',self.py_role)

py1=Python('Documentation','Coding','Training Models')
py1.roles()

''' Hierarchical Inheritance '''
class House:
    def __init__(self,locality):
        self.locality=locality

class Flat(House):
    # to maintain sequence 
    def __init__(self,building,locality):
        super().__init__(locality)
        self.building=building

    def flat(self):
        print('Flat is in' ,self.building,' in',self.locality)

class Bungalow(House):
    # to maintain sequence 
    def __init__(self,society,locality):
        super().__init__(locality)
        self.society=society

    def bungalow(self):
        print('Bangalow is in ' ,self.society,' in',self.locality)


flat1=Flat('Life Republic','Pune')
flat1.flat()
bung1=Bungalow('A1 Developers','Mumbai')
bung1.bungalow()