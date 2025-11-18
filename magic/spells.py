from random import randint

def fireball(caster, target):
    damage = randint(10, 20)
    target.hp -= damage
    caster.mana -= 5
    return damage

def frostbolt(caster, target):
    damage = randint(5, 12)
    target.hp -= damage
    caster.mana -= 3
    return damage
