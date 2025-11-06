import core.entity
import random

class Orc(core.entity.Entity):
    weapon_opts = ["knife", "sword", "axe"]
    def __init__(self, name: str):
        super().__init__(name)
        self.hp = 50
        self.type = "orc"
        self.speed = random.randint(0, 5)
        self.power = random.randint(10, 15)
        self.armor_rating = random.randint(2, 8)
        self.weapon = Orc.weapon_opts[random.randint(0, 2)]

    def speak(self):
        print(f"the {self.type} {self.name} is angry")

    def attack(self):
        attacking_dice_speed = random.randint(1, 20) + self.speed
        return attacking_dice_speed