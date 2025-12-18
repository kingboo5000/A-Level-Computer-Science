class Item:
    def __init__(self, name, price, fragile):
        self._name = name
        self.price = price
        self.fragile = fragile

    def getname(self):
        return self.name
    
    def setName (self, newName):
        if len(newName) == 0:
            return
        
        self.name = newName

apple = Item("apple", 4.99, True)

# print(apple.price)#this proves this isn't encapsulated as it can be accessed in attribute directly
# apple.setName("")
print(apple.getname())

