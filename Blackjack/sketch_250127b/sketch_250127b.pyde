# Preload images in the setup function
def setup():
    size(600, 400)
    
    global spades, clubs, diamonds, hearts, card  # loads images of card symbols
    spades = loadImage("spadestransparent.png")
    clubs = loadImage("clubstransparent.png")
    diamonds = loadImage("diamondstransparent.png")
    hearts = loadImage("heartstransparent.png")
    
    images = {'spades': spades, 'clubs': clubs, 'diamonds': diamonds, 'hearts': hearts}
    
    # Create a new card with the loaded images
    card = Card("Spades", 14, images)
    
    if card:
        card.showImage(x_offset, y_position, card_width, card_height)
        
    
