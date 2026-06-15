# სავარჯიშო 1
class Character:

    def __init__(self, name,health,power):
        self.name = name
        self.health = health
        self.power = power

    def attack(self,target):
        target.health -= self.power
        print(f"{self.name} attacks {target.name}")
        print(f"{target.name} health: {target.health}")

        if target.health <= 0:
            print(f"{target.name} defeated!")
            print(f"{self.name} wins!\n")
        else:
            print(f"{target.name} wins!")


class Warrior(Character):

    def __init__(self, name):
        super().__init__(name,100,300)

class Mage(Character):

    def __init__(self, name):
        super().__init__(name,350,200)


class Archer(Character):

    def __init__(self, name):
        super().__init__(name,150,350)


print("Warrior vs Mage ")
warrior = Warrior("Warrior")
mage = Mage("Mage")
warrior.attack(mage)

print("Mage vs Archer ")
mage = Mage("Mage")
archer = Archer("Archer")
mage.attack(archer)

print("Archer vs Warrior ")
warrior = Warrior("Warrior")
archer = Archer("Archer")
archer.attack(warrior)

# სავარჯიშო 2
# import random
# class Monster:
#
#     def __init__(self, name,monster_type):
#         self.name = name
#         self.monster_type = monster_type
#
#     @classmethod
#     def create_from_level(cls, level, name):
#         if level <= 5:
#             return cls(name, "Low-level monster")
#         elif level <= 10:
#             return cls(name, "Mid-level monster")
#         else:
#             return cls(name, "high-level monster")
#
#     def show(self):
#         print(f"{self.name} - {self.monster_type}")
#
# monster_name = None
# monsters = []
# for i in range(10):
#     monster_name = input(f"What will be {i+1} monster name ?")
#     monster = Monster.create_from_level(random.randint(1,15),monster_name,)
#     monsters.append(monster)
# print("M O N S T E R S")
#
# for monster in monsters:
#     monster.show()

# სავარჯიშო 3
import random

class SlotMachine:
    def __init__(self, symbols):
        self.symbols = symbols

    @staticmethod
    def create_symbols(symbols):
        return random.choice(symbols)

    @classmethod
    def difficulty(cls,level):
        if level == 1:
            return cls(["A","B","C"])
        elif level == 2:
            return cls(["A","B","C","D","E","F"])
        else:
            return cls(["A","B","C","D","E","F","G","H","I","J"])

    def spin(self):
        result = []
        for _ in range(3):
            result.append(self.create_symbols(self.symbols))

        print(result)

        if result[0] == result[1] and result[0] == result[2]:
            print("You win!")
            return True

        else:
            print("You lose!,Try again!")
            return False

level = 1
slotMachine = SlotMachine.difficulty(level)
count = 0
while True:
    if slotMachine.spin():
        level += 1
        print("Level Up! New level:", level)
        slotMachine = SlotMachine.difficulty(level)

        if level > 3:
            print("Sorry, there are only three levels!")
            print("Maximum level reached!")
            break

    count +=3
print(count)

# სავარჯიშო 4

import random

class Hero:
    def __init__(self, name):
        self.name = name
        self.__health = 200
        self.__score = 0

    @staticmethod
    def random_event():
        return random.choice(["score", "damage"])

    @classmethod
    def create_name(cls, name):
        return cls(name)

    def play(self):
        event = self.random_event()

        if event == "score":
            self.__score += 1
            print("Score: +1")
        else:
            self.__health -= 10
            print("Health: -10")

        print(f"Health: {self.__health}")
        print(f"Score: {self.__score}\n")

        return self.__health > 0


class SuperHero(Hero):
    def __init__(self, name, power):
        super().__init__(name)
        self.power = power


hero = SuperHero("Superman","Flight")

while hero.play():
    pass

print("Game Over!")

# სავარჯიშო 5

import random


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank} {self.suit}"


class Deck:
    def __init__(self, cards):
        self.__cards = cards

    @property
    def cards(self):
        return self.__cards

    @classmethod
    def create_deck(cls):
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        ranks = ["A", "2", "3", "4", "5", "6",
                 "7", "8", "9", "10", "J", "Q", "K"]


        cards = []
        for suit in suits:
            for rank in ranks:
                cards.append(Card(rank,suit))

        return cls(cards)

    @staticmethod
    def shuffle(cards_list):
        random.shuffle(cards_list)

    def deal_deck(self, amount):
        hand = self.__cards[:amount]
        self.__cards = self.__cards[amount:]
        return hand

deck = Deck.create_deck()

Deck.shuffle(deck.cards)

hand = deck.deal_deck(5)

print("Player Cards")

for card in hand:
    print(card)

ranks = [card.rank for card in hand]

pair_found = False

for rank in ranks:
    if ranks.count(rank) >= 2:
        pair_found = True
        break

if pair_found:
    print("\nPair Found!")
else:
    print("\nNo Pair!")