from abc import ABC, abstractmethod

class Entity(ABC):
    def __init__(self):
        self.name = ""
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

