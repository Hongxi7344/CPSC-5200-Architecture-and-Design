from abc import ABC, abstractmethod

# Large interface with methods unrelated to some implementations
class Worker(ABC):
    @abstractmethod
    def work(self):
        pass

    @abstractmethod
    def eat(self):
        pass

# Robot implements the Worker interface
class Robot(Worker):
    def work(self):
        print("Robot is working.")

    def eat(self):
        # Robots don't eat
        raise NotImplementedError("Robots don't eat!")

if __name__ == '__main__':
    robot = Robot()
    robot.work()
    robot.eat()