from pokemon import Pokemon
from battle import battle

def main():
    pikachu = Pokemon("Pikachu", 35, 12, 5)
    charmander = Pokemon("Charmander", 30, 10, 4)

    battle(pikachu, charmander)

if __name__ == "__main__":
    main()
