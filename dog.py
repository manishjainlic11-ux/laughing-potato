class Dog:
    animal = "Dog"  

    def __init__(self, breed, colour):
        self.breed = breed  
        self.colour = colour  



dog1 = Dog("Corgi", "Orange and White")
dog2 = Dog("German Shepherd", "Black and Tan")
print(Dog.animal, dog1.breed, dog1.colour)
print(Dog.animal, dog2.breed, dog2.colour)
