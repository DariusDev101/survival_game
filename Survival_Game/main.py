import json
import os
from inventory import Inventory
from player import Player
inventory = Inventory()
player = Player(inventory)
player.player_settings()


class MainMenu:
    def __init__(self, player, inventory):
        self.player = player
        self.inventory = inventory

    def info(self):
        os.system("cls")
        if self.player.health <= 0 or self.player.hunger <= 0 or self.player.thirst <= 0 or self.player.energy <= 0:
            self.player.is_alive = False
            self.player.death_screen()
            self.player.restart()
            os.system("cls")
            self.info()
            self.menu()
            self.menu_choice()
            return

        if self.player.health > 100:
            self.player.health = 100
        if self.player.hunger > 100:
            self.player.hunger = 100
        if self.player.thirst > 100:
            self.player.thirst = 100
        if self.player.energy > 100:
            self.player.energy = 100

        if self.player.day >= 30:
            self.player.win()
            os.system("cls")
            self.info()
            self.menu()
            self.menu_choice()
            return

        print(f"""
=========================
🌴 Survival: The Island🌴
=========================
\033[1m Survive until Day 30! \033[0m
🗓️  Day: {self.player.day}
❤️  Health: {self.player.health}
🍖 Hunger: {self.player.hunger}
💧 Thirst: {self.player.thirst}
⚡ Energy: {self.player.energy} 

🥥 Coconut = {self.inventory.coconut}
🍌 Banana = {self.inventory.banana}
🥭 Mango = {self.inventory.mango}""")

    def menu(self):
        print("""
======================
        Menu
======================
[1] Explore
[2] Consume(eat/drink)
[3] Sleep
[4] Rules/Mechanics
[5] Credits
[6] Save/Load file(json)
[0] Exit
""")

    def menu_choice(self):
        self.choice = input("Chose an option: ").strip()
        if self.choice == "1":
            self.player.explore()
            self.info()
            self.menu()
            self.menu_choice()
        elif self.choice == "2":
            self.player.eat()
            self.info()
            self.menu()
            self.menu_choice()
        elif self.choice == "3":
            self.player.sleep()
            self.info()
            self.menu()
            self.menu_choice()
        elif self.choice == "4":
            self.player.rules()
            self.info()
            self.menu()
            self.menu_choice()
        elif self.choice == "5":
            self.player.credits()
            self.info()
            self.menu()
            self.menu_choice()
        elif self.choice == "6":
            self.player.save()
            self.info()
            self.menu()
            self.menu_choice()
        elif self.choice == "0":
            exit()
        else:
            self.info()
            self.menu()
            self.menu_choice()


i1 = MainMenu(player, inventory)
i1.info()
i1.menu()
i1.menu_choice()
