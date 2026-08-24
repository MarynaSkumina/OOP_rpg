class Character:
    def __init__(self, *, level: int) -> None:
        self.level = level
        self.health_points = self.base_health_points * level
        self.attack_power = self.base_attack_power * level

    def attack(self, *, target: "Character") -> None:
        print(f"{self.character_name} attacks {target.character_name} ({target.health_points}) with power {self.attack_power}!")
        target.health_points -= self.attack_power
        print(f"After attack {target.character_name} has {target.health_points} health points left.")

    def is_alive(self) -> bool:
        return self.health_points > 0

    def __str__(self):
           return f"Elf(level={self.level}, health_points={self.health_points}, attack_power={self.attack_power})" 


class Ork(Character):
    base_health_points = 100
    base_attack_power = 10
    character_name = "Ork"


class Elf(Character):
    base_health_points = 50
    base_attack_power = 15
    character_name = "Elf"


def fight(*, character_1: Character, character_2: Character) -> None:
    while character_1.is_alive() and character_2.is_alive():
        character_1.attack(target=character_2)
        if character_2.is_alive():
            character_2.attack(target=character_1)

    print(f"Character 1: {character_1}, is_alive {character_1.is_alive()}")
    print(f"Character 2: {character_2}, is_alive {character_2.is_alive()}")


ork = Ork(level=1)
elf = Elf(level=1)

fight(character_1=ork, character_2=elf)


# Ork attacks Elf (50) with power 10!
# After attack Elf has 40 health points left.
# Elf attacks Ork (100) with power 15!
# After attack Ork has 85 health points left.
# Ork attacks Elf (40) with power 10!
# After attack Elf has 30 health points left.
# Elf attacks Ork (85) with power 15!
# After attack Ork has 70 health points left.
# Ork attacks Elf (30) with power 10!
# After attack Elf has 20 health points left.
# Elf attacks Ork (70) with power 15!
# After attack Ork has 55 health points left.
# Ork attacks Elf (20) with power 10!
# After attack Elf has 10 health points left.
# Elf attacks Ork (55) with power 15!
# After attack Ork has 40 health points left.
# Ork attacks Elf (10) with power 10!
# After attack Elf has 0 health points left.
# Character 1: Elf(level=1, health_points=40, attack_power=10), is_alive True
# Character 2: Elf(level=1, health_points=0, attack_power=15), is_alive False