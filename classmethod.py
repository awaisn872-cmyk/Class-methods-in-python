# a class method is bound to class and receive the class as an implicit first argument
# note ="static method can not access or modify class state and generally for utility"

class person:
    name="Anonymus"
    
     #def changename(self,name):
       #self .__class__.name="ali" 
       #self__class__.,person.
       
       
    @classmethod
    def changename(cls,name):
        cls.name=name
        
        
p1=person()
p1.changename("Awais")       
print(p1.name)
print(person.name)