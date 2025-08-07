#Alishba Ahmed
from card_utils import create_deck, draw_cards

deck = create_deck()
hand = draw_cards(deck, 2)
print("Your hand:", hand)
