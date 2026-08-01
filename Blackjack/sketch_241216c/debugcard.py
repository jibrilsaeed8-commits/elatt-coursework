from debughand import Hand
class Card():
    def __init__(self, suit, character, images):
        self.suit = suit
        self.character = character
        
    def changeSymbol(self):
        if self.character in [11, 12, 13, 14]:
            symbols = {14: "Ace", 13: "King",  12: "Queen",  11: "Jack"}
            return symbols [self.character]
        return str (self.character)
    
    def showImage(self, x_offset, y_position, card_width, card_height)
    rect(x_offset, y_position, card_width, card_height)
    text(16)
    textAlign(CENTER, CENTER)
    text(self.changeSymbol(), x_offset + card_width/2, y_position + card_height/2)
