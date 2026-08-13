from abc import ABC, abstractmethod

class Bird(ABC):
    @abstractmethod
    def move(self):
        pass

class FlyingBird(Bird):
    def move(self):
        print("I can fly!")

class NonFlyingBird(Bird):
    def move(self):
        print("I walk or swim.")

class Penguin(NonFlyingBird):
    pass

class Sparrow(FlyingBird):
    pass

if __name__ == '__main__':
    penguin = Penguin()
    penguin.move()
    sparrow = Sparrow()
    sparrow.move()