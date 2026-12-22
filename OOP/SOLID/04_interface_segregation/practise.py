from abc import ABC, abstractmethod


class Worker(ABC):

    @abstractmethod
    def work(self):
        pass


class Eater(ABC):

    @abstractmethod
    def eat(self):
        pass


class Human(Worker, Eater):

    def work(self):
        print("Human working")

    def eat(self):
        print("Human eating")


class Robot(Worker):

    def work(self):
        print("Robot working")


human = Human()
human.work()
human.eat()

robot = Robot()
robot.work()
