class house:
    def __init__(self,wall,floor):
        self.wall = wall
        self.floor = floor
    def bedroom(self):
        print("Colour of bedroom walls is {} and colour of the floor is {}".format(self.wall,self.floor))
    def kitchen(self):
        print("Colour of kitchen walls is {} and colour of the floor is {}".format(self.wall,self.floor))
    
obj = house("green","brown")
obj.kitchen()
obj.bedroom()