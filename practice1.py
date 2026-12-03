# name=input("enter your name:")
# print("good afternoon ",name)
# print(f"good afternoon,{name}")

# letter='''dear </name/>,
# \tyou are selected!
# </date>'''
# print(letter.replace("</name/>","RAjnish").replace("</date","2082,ashwin 2"))



# name="Rajnish is a good   boy and"
# print(name.find("  "))


class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __str__(self):
        return f"{self.name} {self.age}"    
        
obj=person("rajnish",19)
print(obj)
# print(obj.name)
# print(obj.age)        
   
