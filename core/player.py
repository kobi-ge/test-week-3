import core.entity
import random

class Player(core.entity.Entity):
    profession_opts = ["warrior", "healing"]
    def __init__(self, name: str):
        super().__init__(name)
        self.hp = 50
        self.speed = random.randint(5,10)
        self.power = random.randint(5,10)
        self.armor_rating = random.randint(5,15)
        self.profession = Player.profession_opts[random.randint(0, 1)]

    def speak(self):
        print(f"player name: {self.name}")

    def attack(self):
        pass

    def set_hp(self):
        if self.profession == "healing":
            self.hp += 10
        return self.hp

