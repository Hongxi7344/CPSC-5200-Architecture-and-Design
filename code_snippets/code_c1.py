class Bird:
    def fly(self):
        print("I can fly!")

class Penguin(Bird):
    def fly(self):
        raise Exception("Penguins cannot fly!")

if __name__ == '__main__':
    bird = Bird()
    bird.fly()
    penguin = Penguin()
    penguin.fly()
