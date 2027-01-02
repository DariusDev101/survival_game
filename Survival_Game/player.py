
import json
import sys
import time
import os
import random
from inventory import Inventory
inventory = Inventory()


class Player:

    def __init__(self, inventory, health=100, hunger=100, thirst=100, energy=100, day=0, is_alive=True):
        self.health = health
        self.hunger = hunger
        self.thirst = thirst
        self.energy = energy
        self.day = day
        self.is_alive = is_alive
        self.inventory = inventory

    def player_settings(self):
        self.health = random.randint(85, 100)
        self.hunger = random.randint(85, 100)
        self.thirst = random.randint(85, 100)
        self.energy = random.randint(85, 100)

    def death_screen(self):
        os.system("cls")
        if self.is_alive == False:
            print(f"""
===============
   You Died
===============
""")
            print("[1] Restart(game)")
            print("[2] Exit")
            self.death_choice = input("Chose an option: ").strip()
            if self.death_choice == "1":
                os.system("cls")
                self.restart()
                return
            else:
                exit()

    def explore(self):
        os.system("cls")
        print("""
================
    Explore
================
""")
        print("Exploring", end=" ", flush=True)
        for i in range(3):
            time.sleep(1)
            print(".", end=" ", flush=True)
        if self.health <= 0 or self.hunger <= 0 or self.thirst <= 0 or self.energy <= 0:
            self.is_alive = False
            self.death_screen()

        self.day += 1
        self.health -= random.randint(5, 10)
        self.hunger -= random.randint(10, 20)
        self.thirst -= random.randint(10, 20)
        self.energy -= random.randint(10, 20)
        self.inventory.coconut += random.randint(0, 1)
        self.inventory.banana += random.randint(0, 1)
        self.mango_chance = random.randint(1, 100)
        if self.mango_chance <= 20:
            self.inventory.mango += 1
        else:
            self.inventory.mango += 0

    def eat(self):
        os.system("cls")
        print("""
=================
   Consumables
=================
""")
        print(f"""
[1] Coconut: {self.inventory.coconut}
[2] Banana: {self.inventory.banana}
[3] Mango: {self.inventory.mango}
""")
        self.consume_choice = input("What would you like to consume: ").strip()
        if self.consume_choice == "1":
            if self.inventory.coconut <= 0:
                print("There are no coconuts to consume!")
                print()
                print("[1] Main Menu")
                print("[2] Try again")
                self.nococonuts_choice = input("Chose an option: ")
                if self.nococonuts_choice == "1":
                    exit
                elif self.nococonuts_choice == "2":
                    self.eat()
            elif self.inventory.coconut > 0:
                print("Drinking", end=" ", flush=True)
                for i in range(3):
                    time.sleep(1)
                    print(".", end=" ", flush=True)
                self.health += 5
                self.hunger += 5
                self.thirst += 25
                self.energy += 5

                self.inventory.coconut -= 1
                print("You comsuned a coconut!")
                print()
                print("[1] Main Menu")
                print("[2] Try again")
                self.coconuts_choice = input("Chose an option: ")
                if self.coconuts_choice == "1":
                    exit
                elif self.coconuts_choice == "2":
                    self.eat()
        elif self.consume_choice == "2":
            if self.inventory.banana <= 0:
                print("There are no bananas to consume!")
                print()
                print("[1] Main Menu")
                print("[2] Try again")
                self.nobananas_choice = input("Chose an option: ")
                if self.nobananas_choice == "1":
                    exit
                elif self.nobananas_choice == "2":
                    self.eat()
            elif self.inventory.banana > 0:
                print("Eating", end=" ", flush=True)
                for i in range(3):
                    time.sleep(1)
                    print(".", end=" ", flush=True)
                self.health += 5
                self.hunger += 25
                self.thirst += 10
                self.energy += 5

                self.inventory.banana -= 1
                print("You consumed a banana!")
                print()
                print("[1] Main Menu")
                print("[2] Try again")
                self.bananas_choice = input("Chose an option: ")
                if self.bananas_choice == "1":
                    exit
                elif self.bananas_choice == "2":
                    self.eat()
        elif self.consume_choice == "3":
            if self.inventory.mango <= 0:
                print("There are no mangoes to consume!")
                print()
                print("[1] Main Menu")
                print("[2] Try again")
                self.nomangoes_choice = input("Chose an option: ")
                if self.nomangoes_choice == "1":
                    exit
                elif self.nomangoes_choice == "2":
                    self.eat()
            elif self.inventory.mango > 0:
                print("Eating", end=" ", flush=True)
                for i in range(3):
                    time.sleep(1)
                    print(".", end=" ", flush=True)
                self.health += 25
                self.hunger += 30
                self.thirst += 25
                self.energy += 25

                self.inventory.mango -= 1
                print("You consumed a mango!")
                print()
                print("[1] Main Menu")
                print("[2] Try again")
                self.mangoes_choice = input("Chose an option: ")
                if self.mangoes_choice == "1":
                    exit
                elif self.mangoes_choice == "2":
                    self.eat()

    def sleep(self):
        os.system("cls")
        print("""
===============
     Sleep
===============
""")
        self.sleep_health = 20
        self.health += self.sleep_health
        self.hunger -= 10
        self.thirst -= 10
        self.sleep_energy = 70
        self.energy += self.sleep_energy
        print("Sleeping", end=" ", flush=True)
        for i in range(3):
            time.sleep(1)
            print(".", end=" ", flush=True)

        self.day += 1

        self.attack_chance = random.randint(1, 100)
        if self.attack_chance <= 25:
            print("You were attacked by an animal last night!")
            self.attack_damage = random.randint(21, 30)
            self.attack_energy = random.randint(75, 85)
            self.health -= self.attack_damage
            self.energy -= self.attack_energy
            print()
            print(f"Health damage: {self.sleep_health-self.attack_damage}")
            print(f"Energy damage: {self.sleep_energy-self.attack_energy}")

            print()
            print("[1] Go back")
            self.sleep_option = input("Chose an option: ").strip()
            if self.sleep_option == "1":
                return

    def win(self):
        if self.day >= 30:
            print("""
============================================================
 🎊 CONGRATULATIONS! YOU SURVIVED 30 DAYS ON THE ISLAND!🎊
============================================================
""")
            print("[1] Restart(Game)")
            print("[2] Exit(Game)")
            self.win_choice = input("Chose an option: ")
            if self.win_choice == "1":
                self.restart()
            else:
                exit()

    def restart(self):
        self.player_settings()
        self.inventory.default_inventory()
        self.day = 0
        self.is_alive = True

    def rules(self):
        os.system("cls")
        print("""
===============                                                 |         3.Consume: coconut = +5 health
     Rules                                                      |                              +5 hunger
===============                                                 |                              +25 thirst
1. Survive until day 30                                         |                              +5 energy
2. If any of the player's stats reaches 0 or below, you die     |
3. You can consume food and water(coconuts, bananas, mangoes)   |                    banana = +5 health
                                                                |                             +25 hunger
===============                                                 |                             +10 thirst
   Mechanics                                                    |                             +5 energy
===============                                                 |
1. You spawn with random stats between 85-100                   |                    mango = +25 health
                                                                |                            +30 hunger
2. Explore:  health = health - (5-10)                           |                            +25 thirst
             hunger = hunger - (10-20)                          |                            +25 energy
             thirst = thirst - (10-20)                          |
             energy = energy - (10-20)                          |          4.Sleep: +5 health
                                                                |                   -10 hunger
           - chance of dropping: Coconut-50%                    |                   -10 thirst
                                 Banana-50%                     |                   +70 energy
                                 Mango-20%                      |
                                                                |                   25% chance of being attacked during sleep: -(1-9) health
           - one day passes                                     |                                                              -(5-10) energy
                                                                                     - one day passes
""")

        print("[1] Go back")
        self.rules_choice = input("Chose an option: ").strip()
        if self.rules_choice == "1":
            return
        else:
            return

    def credits(self):
        os.system("cls")
        print("""
Game/Program made with Python 3
Programmed by Darius (DariusDev101)
Version 1.0.0

🎊 Thanks for playing! 🎊

""")
        print("[1] Go back")
        self.credits_choice = input("Chose an option: ").strip()
        if self.credits_choice == "1":
            return
        else:
            return

    def save(self):
        os.system("cls")
        print("""
=====================
    Save/Load file
=====================
""")
        print("[1] Save")
        print("[2] Load")
        print("[3] Go back")

        self.save_choice = input("Chose an option: ").strip()
        if self.save_choice == "1":
            data = {
                "health": self.health,
                "hunger": self.hunger,
                "thirst": self.thirst,
                "energy": self.energy,
                "coconut": self.inventory.coconut,
                "banana": self.inventory.banana,
                "mango": self.inventory.mango,
                "day": self.day
            }
            with open("survival_game.json", "w") as file:
                json.dump(data, file, indent=4)
            print("Save successful!")
        elif self.save_choice == "2":
            if os.path.isfile("survival_game.json"):
                with open("survival_game.json", "r") as file:
                    data = json.load(file)
                self.health = data["health"]
                self.hunger = data["hunger"]
                self.thirst = data["thirst"]
                self.energy = data["energy"]
                self.inventory.coconut = data["coconut"]
                self.inventory.banana = data["banana"]
                self.inventory.mango = data["mango"]
                self.day = data["day"]
                print("Load successful!")
            else:
                print()
                print("Save file doesn't exist!")
                print("Load unsuccessful!")
                print()
                print("Going back", end=" ", flush=True)
                for i in range(3):
                    time.sleep(1)
                    print(".", end=" ", flush=True)
