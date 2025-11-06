from core import entity, orc, goblin, player
import random

class Game:
    def __init__(self):
        self.start()

    def start(self):
        self.play_or_exit = self.show_menu()
        self.game_orc = orc.Orc("joe")
        self.game_goblin = goblin.Goblin("jeff")

    def show_menu(self):
        print("welcome to the game")
        flag = False
        while not flag:
            user_choice = input("enter p for play or x exit\n").lower()
            if user_choice in ["p", "x"]:
                flag = True
        return user_choice

    def create_player(self):
        game_player = player.Player("john")
        game_player.set_hp()
        return game_player

    def choose_random_monster(self):
        choice = random.randint(1,2)
        if choice == 1:
            return self.game_orc
        return self.game_goblin

    def battle(self, our_player, monster):
        if self.play_or_exit == "p":
            player_dice_speed = self.roll_dice(6) + our_player.speed
            monster_dice_speed = self.roll_dice(6) + monster.speed
            if player_dice_speed > monster_dice_speed:
                first = monster
                second = our_player
                print(f"{first.name} the {first.type} is starting first")
            else:
                first = our_player
                second = monster
                print(f"{first.name} the player is starting first")

            flag = True
            while flag:
                attacking_dice_speed = self.roll_dice(20) + first.speed
                if attacking_dice_speed > second.armor_rating:
                    print("hit")
                    damage = self.roll_dice(6) + first.power
                    if type(first) != player.Player:
                        second.hp -= self.calculate_monster_hit(monster, damage)
                    else:
                        second.hp -= damage
                    print(f"attacked life decreased to {second.hp}")
                    if self.is_dead(second):
                        print(f"{first.name} has won the game")
                        flag = False
                else:
                    print(f"{first.name} has missed, switching turns now")
                    first, second = second, first
        else:
            print("exiting the game")

    def is_dead(self, attacked):
        return attacked.hp <= 0

    def roll_dice(self, sides):
        number = random.randint(1, sides)
        return number

    def calculate_monster_hit(self, monster, damage):
        if monster.weapon == "knife":
            return damage * 0.5
        elif monster.weapon == "sword":
            return damage
        return damage * 1.5


