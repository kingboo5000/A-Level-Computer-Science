import random

suit = ["⟡","♠","♡","♣"]
class card:
    def __init__(self, value, type):
        self.value = value
        self.type = type

    def getCard(self):
        if self.value == 1:
            self.value = "Ace"
        elif self.value == 11:
            self.value = "J"
        elif self.value == 12:
            self.value = "Q"
        elif self.value == 13:
            self.value = "K"

        return self.value , "of" , self.type


    # def valueConvert(self):
    #     if self.value == "J":
    #         return 11
    #     elif self.value == "Q":
    #         return 12
    #     elif self.value == "K":
    #         return 13
        





class deck:
    def __init__(self , size):
        self.size = size
        self.cardStore = []


    def generateDeck(self):
        for i in range(self.size):
            i = i + 1
            cardV = card( i%13 + 1 , suit[i//13%4])

            self.cardStore.append(cardV)

        return self.cardStore
    
    def printDeck(self):
        for item in self.cardStore:
            # carditem = card.getCard(item)
            # if carditem == 100000:
            #     item += 1
            # else:
            print(item.getCard())

    def shuffle(self):
        random.shuffle(self.cardStore)

    def draw(self):
        cardCount = 0

        drawnCard = self.cardStore[cardCount]
        # self.cardStore[cardCount] = 100000
        cardCount = cardCount + 1
        

        return drawnCard
    
class hand:
    def __init__(self):
        self.hand = []
    
    def getCard(self):
        self.hand.append(actualdeck.draw())

    def printhand():
        for item in self.hand:
            pass


    

actualdeck = deck(52)

actualhand = hand()


actualdeck.generateDeck()
# actualdeck.shuffle()
#actualdeck.printDeck()
actualdeck.draw()

actualhand.getCard()

#actualdeck.printDeck()
actualhand.hand()

