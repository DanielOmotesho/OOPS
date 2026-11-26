#oops-object oriented programming in which we write the code to represent the real thing as objects
#self refers to the current object in creation
# a class is a blueprint which can be used to create as many objects as we want
class fruit:
    """__init__() – Constructor. It executes automatically when an object is created.
    self – Refers to the current object.
    self.color – Stores the color of that particular fruit."""

    def __init__(self,name,color,taste,shape,preference):
        self.name = name
        self.color = color 
        self.taste = taste
        self.shape = shape
        self.preference = preference
#getter method - used to get or retrieve an attribute values
    def get_preference(self):
        return self.preference
#setter method -  used to update an attribute value
    def set_preference(self,new_p):
        self.preference = new_p
        #showing all the values of an object
    def show (self):
        print("Hello i am a fruit named {} with {} colour, {} in taste, {} in shape, in my preference list it comes at number {}".format (self.name,self.color, self.taste,self.shape,self.preference))
    


#creating objects/instances for the class
mango = fruit("mango","yellow","sweet","oval",1)
strawberry = fruit("strawberry","red","sweet and sour","triangular",3)
apple = fruit("apple","green","sour","spherical",5)

apple.show()
strawberry.show()
mango.show()

apple.get_preference()
apple.set_preference(4)
apple.show()
