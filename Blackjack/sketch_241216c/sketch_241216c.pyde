from debughand import Hand
from debugcard import Card
from debugdeck import Deck
def setup():
    size(600, 400)
    
    global spades, clubs, diamonds, hearts
    spades = loadImage("spadestransparent2.png")
    clubs = loadImage("clubstransparent2.png")
    diamonds = loadImage("diamondstransparent2.png")
    hearts = loadImage("heartstransparent2.png")
    
    images = {'spades': spades, 'clubs': clubs, 'diamonds': diamonds, 'hearts': hearts}

def draw():
    global spades, clubs, diamonds, hearts, card, images
    background(255)
    card_width = 80
    card_height = 120
    x_offset = 20
    y_position = 200
    
    
card = Card('clubs',0,0)

deck = Deck()
deck.shuffleDeck()

hand = Hand()
hand.addCard(deck.dealCards())
