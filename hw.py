#class
class Car:
#init function
    def __init__(self,color,model,speed):
       #attributes
        self.color = color 
        self.model = model
        self.speed = speed

    def get_speed(self):
        return self.speed

    def set_speed(self,new_speed):
        self.speed = new_speed
       #showing all the values of an object
    def show (self):
        print(" i am a car with {} colour, {} model, {}mph speed".format (self.color, self.model,self.speed))
    

#2 car objects
bmw = Car("blue","3_series","60")
mercedes = Car("black","s_class","100")


bmw.show()
mercedes.show()


bmw.get_speed()
bmw.set_speed(90)
bmw.show()
