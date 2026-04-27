class Pokemon:
    def __init__(self, name, hp, attack, defense):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.attack = attack
        self.defense = defense

    def is_fainted(self):
        return self.hp <= 0

    def take_damage(self, damage):
        self.hp = max(0, self.hp - damage)

    def __str__(self):
        return f"{self.name} (HP: {self.hp}/{self.max_hp})"
