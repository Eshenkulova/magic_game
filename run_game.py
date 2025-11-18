from magic import Mage, Monster, fireball, frostbolt

def main():
    hero = Mage("Адэлина")
    goblin = Monster("Гоблин", 40)

    print("Бой начинается!\n")

    hero.cast(fireball, goblin)
    hero.cast(frostbolt, goblin)

    print("\nБой окончен!")

if __name__ == "__main__":
    main()
