class Hand():
    def __init__(self):
        self.cards = []

    def addCard(self, card):
        if card != None:
            self.cards.append(card)
    
    def score(self):
        total_score = 0
        ace_count = 0

        for card in self.cards:
            
            if card == None:
                continue
            
            card_value2 = card.character

            if card_value == 11 or card_value == 12 or card_value == 13:
                total_score += 10
            elif card_value == 14:
                total_score += 11
                ace_count += 1
            else:
                total_score += card_value
            while total_score > 21 and ace_count:
                total_score -= 10
                ace_count -= 1
        return total_score
    
    def display(self, x_offset, y_position, card_width, card_height, images):
        count = 1
        for card in self.cards:
            card.showImage((x_offset+card_width)*count, y_position, 80, 120, images)
            count += 1
        
# for idx, card in enumerate(self.cards):
#         card_x = x_offset + idx * (card_width + 10)
#         if card.suit in images:
#             images[card.suit].resize(80, 120)
#             image(images[card.suit], x_offset, y_position, card_width, card_height)
#             text(card_value, x_offset + card_width / 2, y_position + card_height / 2)
