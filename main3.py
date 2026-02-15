class student:
    grade=6
    totalmarks=506

    def __init__(self,name,age):
        self.name=name
        self.age= age 
ayan=student('Ayan',11)
friend=student('figaro',12)
print('Hi I am',ayan.name,'I am in graade',ayan.grade,'My age is ',ayan.age,'My total marks i acheived are',ayan.totalmarks)
print("My friend's name is ",friend.name,'He is in class ',friend.grade,'His age is',friend.age,'His total marks acheived are same as',friend.totalmarks)
print("{} is my friend's  name and his age is {}".format(friend.name,friend.age))