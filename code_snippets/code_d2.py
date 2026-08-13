from abc import ABC, abstractmethod

# Smaller interfaces
class Workable(ABC):
    @abstractmethod
    def work(self):
        pass

class Eatable(ABC):
    @abstractmethod
    def eat(self):
        pass

# Human implements both interfaces
class Human(Workable, Eatable):
    def work(self):
        print("Human is working.")

    def eat(self):
        print("Human is eating.")

# Robot implements only the Workable interface
class Robot(Workable):
    def work(self):
        print("Robot is working.")

if __name__ == '__main__':
    human = Human()
    human.work()
    human.eat()
    robot = Robot()
    robot.work()
    # robot.eat()  # This will raise an error