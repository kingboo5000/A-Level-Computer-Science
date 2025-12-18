#parent or super class
class Animal:
    def __init__ (self, animalType, legs, colour, Alive):
        self.animalType = animalType
        self.legs = legs
        self.colour = colour
        self.alive = True

    def inspect(self):
        print("You looked at the " , self.animalType)
        print("it is" , self.colour , "and has" , self.legs , "legs")

    def makeNoise(self):
        if self.alive:
            print("The" , self.animalType , "makes a noise.")
        else:
            print("The" , self.animalType , "makes no noise...")

#child class
class Fish(Animal):
    # def __init__(self, colour):
    #     self.animalType = "Fish"
    #     self.legs = 0 
    #     self.colour = colour
    #     self.alive = True

    def __init__(self, colour):
        super().__init__("Fish" , 0 , colour)
    
    def makeNoise(self):
        if self.alive == True:
            print("blub....")
        else:
            print("The fish seems to be stationary... for a long time")

fish = Fish("Yellow")
fish.inspect()


dog = Animal("Dog" , 4 , "Grey" , True)
dog.makeNoise()
dog.inspect()