class Card: 
    def __init__(self, suit, character, images): 
        self.suit = suit
        self.character = character
        self.images = {'spades': loadImage("spadestransparent.png"), 'clubs': loadImage("clubstransparent.png"), 'diamonds': loadImage("diamondstransparent.png"), 'hearts': loadImage("heartstransparent.png")}
        
         def showImage(self, x, y, card_width, card_height):
        background(255)
        fill(255)
        stroke(1)
        rect(x, y, card_width, card_height)
        
        # Resize and display the image for the appropriate suit
        card_image = self.images.get(self.suit.lower())  # Get the correct image based on suit
        
        if card_image:
            card_image.resize(card_width, card_height)
            image(card_image, x, y)
        else:
            print(f"Error: Image for {self.suit} not found!")
        
        # Optionally, you can display the card name
        textSize(16)
        textAlign(CENTER, CENTER)
        text(self.characterName(), x + card_width / 2, y + card_height / 2)
    
    def characterName(self):
        # Returns the character name for face cards, otherwise returns the number
        if self.character == 11:
            return "Jack"
        elif self.character == 12:
            return "Queen"
        elif self.character == 13:
            return "King"
        elif self.character == 14:
            return "Ace"
        else:
            return str(self.character)
        
        
