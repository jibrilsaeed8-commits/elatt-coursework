from Hand import Hand
class Card: 
    def __init__(self, suit, character, images): 
        self.suit = suit
        self.character = character
        #self.images = {'spades': loadImage("spadestransparent.png"),'clubs': loadImage("clubstransparent.png"), 'diamonds': loadImage("diamondstransparent.png"), 'hearts': loadImage("heartstransparent.png")}
        

    def changeSymbol(self):
        if self.character in [11, 12, 13, 14]:
            symbols = {14: "Ace",  13: "King",  12: "Queen",  11: "Jack"}
            print(self.character)
            return symbols [self.character]
        return str (self.character)

    # def showCard(self):
    #     return str(self.changeSymbol()) + ' of ' + str(self.suit)
    
    def showImage(self, x_offset, y_position, card_width, card_height, images):
#       background(255)
        fill(255)
        stroke(1)
        # printed 14 and aa
        rect(x_offset, y_position, card_width, card_height)
        textSize(16)
        # didn't print number 14 here
        textAlign(CENTER, CENTER)
        fill(169, 169, 169)
        text(self.changeSymbol(), x_offset + card_width/2, y_position + card_height/2)
        # printed number 14 and then aa
        # images[self.suit].resize(80, 120)
        image(images[self.suit],  x_offset + card_width/2, y_position + card_height/10, 30, 30)
        
        '''
        background(255)
        fill(255)
        stroke(1)
        rect(x, y, card_width, card_height)

        textSize(16)
        textAlign(CENTER, CENTER)
        
        #card_image = self.images['spades']   
        #card_image.resize(80, 120)
        
        # if spades:
        #     spades.resize(80, 120)
        #     image(spades, 20, 200)
            
        # if clubs:
        #     clubs.resize(80, 120)
        #     image(clubs, 20, 200)
        
        # if diamonds:
        #     diamonds.resize(80, 120)
        #     image(diamonds, 20, 200)
        
        # if hearts:
        #     hearts.resize(80, 120)
        #     image(hearts, 20, 200)
        
            
        fill(169, 169, 169)
        text("Ace", 20 + 40, 200 + 60)
        
        card.showImage(x_offset*count, y_position, 80, 120)
        images[self.suit].resize(80, 120)
        image(images[self.suit], (20 + 80 - 40)*count, 200 + 10, 30, 30)
        #image(self.images['spades'],0,0)
        '''
    
        
    
