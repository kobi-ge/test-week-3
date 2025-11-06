from abc import ABC, abstractmethod

class Entity(ABC):
    def __init__(self, name):
        self.name = name
        self.hp = None
        self.speed = None
        self.power = None
        self.armor_rating = None

    @abstractmethod
    def speak(self):
        pass

    @abstractmethod
    def attack(self):
        pass

