import game
from core import *

if __name__ == "__main__":
    a = game.Game()
    starting = a.start()
    game_player = a.create_player()
    mon = a.choose_random_monster()
    print("player hp(lif):", game_player.hp)
    print("monster hp(life):", mon.hp)
    a.battle(game_player, mon)

