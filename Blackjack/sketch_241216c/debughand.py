class Hand():
    def __init__(self):
        self.card = []
        
    def addCard(self, hand):
        if card != None:
            self.card.append(card)
    
    def score(self):
        total_score = 0
        ace_count = 0
        
        for card in self.cards:
            if card == None:
                continue
            
            if card-value == 11 or card_value == 12 or card_value == 13:
                total_score += 10
            elif card_value == 14:
                total_score += 11
                ace_count += 1
            else:
                total_score += card_value
            while total-score > 21 and ace_count:
                total_score -= 10
                ace_count -= 1
            return total_score
        
        def display(self, x_offset, y_position, card_width, card_height, images)
        count -= 1
        for card in self.cards:
            card.showImage((x_offset+card_width)*count, y_position, 80, 120, images)
            count += 1
