#Alishba Ahmed
from card_utils import create_deck, draw_cards
from hand_evaluator import evaluate_hand

deck = create_deck()
your_hand = draw_cards(deck, 2)
community = draw_cards([card for card in deck if card not in your_hand], 5)

print("Your hand:", your_hand)
print("Community cards:", community)

cards = your_hand + community
score = evaluate_hand(cards)
print("Hand score:", score)
