import random
from debugcard import Card
class Deck():
    def __init__(self):
        self.cards = []
        
    def shuffleDeck(self):
        n = len(self.cards)
        cards = self.cards
        for pos in range(n):
            randpos = random.randrange(pos,n)
            cards[pos], cards[randpos] = cards[randpos], cards[pos]
        
        self.cards = cards
        
    def buildDeck(self):
        suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        self.cards = []
        
        for suit in suits:
            for character in range (2, 15):
                self.cards.append(Card(suit, character, None))
        random.shuffle(self.cards)
    
    def dealCards(self):
        if len(self.cards) > 0:
            return self.cards.pop()
        else:
            return None
