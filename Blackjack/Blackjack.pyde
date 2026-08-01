from Blackjack_Class import Blackjack
from Hand import Hand
from Card import Card
from Deck import Deck
card = Card('clubs',0,0)
card2 = Card('hearts',0,0)
card3 = Card('spades',0,0)
card4 = Card('diamonds',0,0)

deck = Deck()
deck.buildDeck()
# deck.shuffleDeck()

hand = Hand()
hand.addCard(deck.dealCards())
hand.addCard(deck.dealCards())

def setup():
    size(600, 400)
    
    global spades, clubs, diamonds, hearts, card, images # loads images of card symbols
    spades = loadImage("spadestransparent.png")
    clubs = loadImage("clubstransparent.png")
    diamonds = loadImage("diamondstransparent.png")
    hearts = loadImage("heartstransparent.png")
    
    #spades, clubs, diamonds, hearts = None, None, None, None
    images = {'spades': spades, 'clubs': clubs, 'diamonds': diamonds, 'hearts': hearts}
                
    # global player_cards, dealer_cards
    # player_cards = []
    # dealer_cards = []
    
    # global deck
    # deck = Deck()
    # deck.buildDeck()
    # deck.shuffleDeck()
    # dealInitialCards()
    
# def dealInitialCards():
#     global player_cards, dealer_cards
    
#     player_cards.append(deck.dealCards())
#     player_cards.append(deck.dealCards())
    
#     dealer_cards.append(deck.dealCards())
#     dealer_cards.append(deck.dealCards())
    
def draw():
    global spades, clubs, diamonds, hearts, card, images
    background(255)
    card_width = 80
    card_height = 120
    x_offset = 20
    y_position = 200
    hand.display(x_offset, y_position, 80, 120, images)
    

    # if card:
    #     card.showImage(x_offset, y_position, 80, 120)
    #     images[card.suit].resize(80, 120)
    #     image(images[card.suit], 20 + 80 - 40, 200 + 10, 30, 30)
    
    # for card in player_cards:
    #     card.showImage(x_offset_player, y_position_player, card_width, card_height)
    #     x_offset_player += 80
        
    #     x_offset_dealer = 20
    #     y_position_dealer = 50
    #     for card in dealer_cards:
    #         card.showImage(x_offset_dealer, y_position_dealer, card_width, card_height)
    #         x_offset_dealer += card_width + 10
            
    # fill(0)
    # textSize(20)
    # if isPlayerTurn:
    #     text("Player's Turn", 20, 30)
    # else:
    #     text("Dealer's Turn", 20, 30)

    
    
        # card.showImage(spades, 0, 0, 50, 50)
        
# def hit():
#     global player_cards
#     new_card = deck.dealCards()
#     player_cards.append(new_card)
        
        # loadImage(hearts, 0, 0, 50, 50)
        
        # if len(game.player.hand.cards) > 0:
        #     game.player.hand.cards[0].showImage(x_offset, y_position, card_width, card_height)
        
    
    
    
    # for card in Blackjack.player.hand.cards:
    #     card.showImage(x_offset, y_position, card_width, card_height)
    #     x_offset += card_width + 10
        
    # x_offset_dealer = 20
    # y_position_dealer = 200
    # for card in Blackjack.dealer.hand.cards:
    #      card.showImage(x_offset_dealer, y_position_dealer, card_width, card_height)
    #      x_offset_dealer += card_width + 10 
    
    
    # def keyPressed():
    #     global player_cards, dealer_cards, isPlayerTurn
        
    # if isPlayerTurn:
    #     if key == 'h' or key == 'H':
    #         new_card = deck.dealCards()
    #         player_cards.append(new_card)
    #         print("Player hits, drawn new card")
        
    #         elif key == 's' or key == 'S':
    #             print("Player stands, no card drawn")
    #             pass
    #     else:
    #         # If it's the dealer's turn, we handle the dealer's actions automatically
    #         print("Dealer is making their move...")
    #         dealerTurn()
            

        
# # if __name__ == "__main__":
# #     game = Blackjack("Player")
# #     game.play()
    
