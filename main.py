#Alishba Ahmed
from card_utils import Card

def str_hand_to_cards(hand_strs):
    return [Card(rank=card[0], suit=card[1]) for card in hand_strs]

from card_utils import create_deck, draw_cards
from mcts import mcts_win_probability

# Draw a random 2-card hand
your_hand = draw_cards(create_deck(), 2)
print("Your hand:", your_hand)

# Run MCTS to get win probability
winrate = mcts_win_probability(your_hand)
print(f"Estimated win rate: {winrate * 100:.2f}%")
