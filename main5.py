class fruits:
    taste="sweet"
    fruit="healthy"
    def __init__(self,name,color):
        self.name=name
        self.color=color
durian=fruits("Durian","Brown")
Kumquat=fruits("Kumquat","Orange")
print("The color of ",durian.name,"is",durian.color,"and it's taste is",fruits.taste,"and it is",fruits.fruit)
print("The color of ",Kumquat.name,"is",Kumquat.color,"and it's taste is",fruits.taste,"and it is",fruits.fruit)
