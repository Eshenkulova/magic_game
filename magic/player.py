class Mage:
    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.mana = 50

    def cast(self, spell, target):
        print(f"{self.name} использует {spell.__name__}!")
        damage = spell(self, target)
        print(f"{target.name} получил {damage} урона. Осталось HP: {target.hp}")
