class Ork:
    def __init__(self, *, level: int) -> None:
        self.level = level
        self.health_point = 100 * level
        self.attack_power = 10 * level

    def attack(self):
        print(f"Ork attacks with power {self.attack_power}!")

    # dunder method for radable format
    def __str__(self):
       return f"Ork(level={self.level}, health_point={self.health_point}, attack_power={self.attack_power})" 

ork = Ork(level=2)
print(ork.level)
print(ork.health_point)
print(ork.attack_power)
ork.attack()
# 2
# 200
# 200
# Ork attacks with power 200!

# manage class attributes
ork.level += 1
print(ork.level)
# 3

print(ork)
# <__main__.Ork object at 0x000001B973F66900> - without string method
# Ork(level=3, health_point=200, attack_power=200)

Ork.attack()
# TypeError: Ork.attack() missing 1 required positional argument: 'self'


class Elf:
    def __init__(self, *, level: int) -> None:
        self.level = level
        self.health_point = 50 * level
        self.attack_power = 15 * level

    def attack(self):
        print(f"Elf attacks with power {self.attack_power}!")

    # dunder method for radable format
    def __str__(self):
       return f"Elf(level={self.level}, health_point={self.health_point}, attack_power={self.attack_power})" 
