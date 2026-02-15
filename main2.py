class fruit:
    taste='sweet'
    # Constructor
    def __init__(self,name,color):
       self.name= name
       self.color = color
    #    Object creation 
apple=fruit('Apple','Red')
mango = fruit('Mango','Yellow')
# Calling function
print(mango.color)
print(apple.name)   
print(mango.name,'is a',mango.taste,'fruit',mango.color,'in color')
print(apple.name,'is a',apple.taste,'fruit',apple.color,'in color')