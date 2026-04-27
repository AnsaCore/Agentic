import random

def calculate_damage(attacker, defender):
    base = attacker.attack - defender.defense
    variance = random.randint(-2, 2)
    return max(1, base + variance)

def battle(p1, p2):
    print(f"Battle starts: {p1} vs {p2}")

    turn = 0
    while not p1.is_fainted() and not p2.is_fainted():
        attacker, defender = (p1, p2) if turn % 2 == 0 else (p2, p1)
        dmg = calculate_damage(attacker, defender)
        defender.take_damage(dmg)
        print(f"{attacker.name} hits {defender.name} for {dmg} damage!")

        turn += 1

    winner = p1 if not p1.is_fainted() else p2
    print(f"{winner.name} wins!")
    return winner
