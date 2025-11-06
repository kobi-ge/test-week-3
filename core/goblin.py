import core.entity
import random

class Goblin(core.entity.Entity):
    weapon_opts = ["knife", "sword", "axe"]
    def __init__(self, name):
        super().__init__(name)
        self.hp = 20
        self.type = "goblin"
        self.speed = random.randint(5, 10)
        self.power = random.randint(5, 10)
        self.armor_rating = 1
        self.weapon = Goblin.weapon_opts[random.randint(0, 2)]

    def speak(self):
        print(f"the angry {self.type} {self.name}")

    def attack(self):
        attacking_dice_speed = random.randint(1, 20) + self.speed
        return attacking_dice_speed



