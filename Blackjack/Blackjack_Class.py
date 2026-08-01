# import random
# from Card import Card
# from Deck import Deck
# from Hand import Hand
# from Player import Player

# class Blackjack():
#     def __init__(self, player_name):
#         self.deck = Deck()
#         self.player = Player(player_name)
#         self.dealer = Player("Dealer")
    
#     def dealInitialCards(self):
#         self.player.addCard(self.deck.dealCards())
#         self.player.addCard(self.deck.dealCards())
#         self.dealer.addCard(self.deck.dealCards())
#         self.dealer.addCard(self.deck.dealCards())
    
#     def playerTurn(self):
#         while self.player.hand.score() <= 21:
#             print (self.player.showHand())
#             choice = input("Do you want to Hit or Stand?").lower()

#             if choice == 'hit':
#                 self.player.addCard(self.deck.dealCards())
#             elif choice == 'stand':
#                 return True
#             else:
#                 print ("Invalid input, Please type 'Hit' or 'Stand'.")
#         return False
    
#     def dealerTurn(self):
#         while self.dealer.hand.score() <= 17:
#             self.dealer.addCard(self.deck.dealCards())
#         print (self.dealer.showHand())
#         return self.dealer.hand.score() <= 21
    
#     def determineWinner(self):
#         player_score = self.player.hand.score()
#         dealer_score = self.dealer.hand.score()
    
#         if player_score > 21:
#             return "Dealer wins, Player busted!"
#         elif dealer_score > 21:
#             return "Player wins, Dealer busted!"
#         elif player_score > dealer_score:
#             return "Player wins!"
#         elif dealer_score > player_score:
#             return "Dealer wins!"
#         else:
#             return "Player and Dealer pushed! (tie)"
    
#     def play(self):
#         self.deck.buildDeck()
#         self.deck.shuffleDeck()
#         self.dealInitialCards()

#         if not self.playerTurn():
#             print ("Player busts, Dealer wins!")
#             return
        
#         if not self.dealerTurn():
#             print ("Dealer busts, Player wins!")
#             return
        
#         print (self.determineWinner())

# # if __name__ == "__main__":
# #     game = Blackjack("Player")
# #     game.play()

import random
from Card import Card
from Deck import Deck
from Hand import Hand
from Player import Player

class Blackjack():
    def __init__(self, player_name):
        self.deck = Deck()
        self.player = Player(player_name)
        self.dealer = Player("Dealer")
        self.isPlayerTurn = True  # Track whose turn it is
    
    def dealInitialCards(self):
        self.player.addCard(self.deck.dealCards())
        self.player.addCard(self.deck.dealCards())
        self.dealer.addCard(self.deck.dealCards())
        self.dealer.addCard(self.deck.dealCards())
    
    def playerTurn(self):
        # Player's turn: they can hit or stand
        while self.player.hand.score() <= 21:
            print(self.player.showHand())
            choice = input("Do you want to Hit or Stand?").lower()
            
            if choice == 'hit':
                self.player.addCard(self.deck.dealCards())
                print("Player hits.")
            elif choice == 'stand':
                print("Player stands.")
                return True
            else:
                print("Invalid input, Please type 'Hit' or 'Stand'.")
        return False  # Player busted
    
    def dealerTurn(self):
        # Dealer's turn: must draw until score is 17 or higher
        while self.dealer.hand.score() < 17:
            self.dealer.addCard(self.deck.dealCards())
            print("Dealer hits.")
        print(self.dealer.showHand())
    
    def determineWinner(self):
        player_score = self.player.hand.score()
        dealer_score = self.dealer.hand.score()
        
        if player_score > 21:
            return "Player busts, Dealer wins!"
        elif dealer_score > 21:
            return "Dealer busts, Player wins!"
        elif player_score > dealer_score:
            return "Player wins!"
        elif dealer_score > player_score:
            return "Dealer wins!"
        else:
            return "It's a tie!"
    
    def play(self):
        # Initialize deck and deal cards
        self.deck.buildDeck()
        self.deck.shuffleDeck()
        self.dealInitialCards()

        # Player's turn
        if not self.playerTurn():
            print("Player busts, Dealer wins!")
            return
        
        # Dealer's turn (if the player didn't bust)
        self.isPlayerTurn = False  # Switch to dealer's turn
        self.dealerTurn()
        
        # Determine the winner
        print(self.determineWinner())
    
    # Key press logic to simulate interaction during player turn
    def keyPressed(self, key):
        if self.isPlayerTurn:
            if key == 'h' or key == 'H':
                # Player hits
                new_card = self.deck.dealCards()
                self.player.addCard(new_card)
                print("Player hits, drawn new card")
            elif key == 's' or key == 'S':
                # Player stands
                print("Player stands, no card drawn")
                self.isPlayerTurn = False  # End player's turn
            else:
                print("Invalid input, Please press 'H' to hit or 'S' to stand.")
        else:
            print("Dealer is making their move...")
            self.dealerTurn()  # Dealer automatically takes their turn after player stands
