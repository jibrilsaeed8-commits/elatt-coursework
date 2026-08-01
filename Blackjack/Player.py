from Hand import Hand

class Player():
    def __init__(self, name):
        self.name = name
        self.hand = Hand()
        self.isdealer = False
    
    def addCard(self, card):
        self.hand.addCard(card)
    
    def score(self):
        return self.hand.score()
    
    def showHand(self):
        if not self.hand.cards:
            return str("{self.name}'s Hand: (No cards dealt yet)")
        hand_str = ', '.join([card.showCard() for card in self.hand.cards])
        return str("{self.name}'s Hand: {hand_str} (Score: {self.hand.score()})")
