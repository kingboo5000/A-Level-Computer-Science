import random

class character:
    #constructor- this will run when a new object (instance) is made

    def __init__(self, name):
        self.name = name
        self.health = 100
        self.strength = 30
        self.agility = 10
        self.defence = 20

    # methods are behaviours for the class
    def inspect(self):
        print("character name:", self.name)
        print("Current health:", self.health)

    def attack(self,target):
        damage = random.randint(1,20)
        print(self.name , "attacked for" , damage , "damage")
        target.takedamage(damage)
        damage = damageBuff
        target.takedamage(damage)
        return damage
        

    def takedamage(self,amount):
        self.health = self.health - amount
        print(self.name , "took" , amount , "damage")
        print("health:" , self.health)

    def strengthAttribute(self):
        damage = attack()
        damageBuff = damage + damage * self.strength
        
    
hero = character("Demitrus")

boss = character("slime")

hero.inspect()
boss.inspect()

hero.attack(boss)
boss.takedamage(0)

hero.inspect()
boss.inspect()