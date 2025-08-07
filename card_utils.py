#Alishba Ahmed

import random
import itertools

SUITS = ['h', 'd', 'c', 's']  # hearts, diamonds, clubs, spades
RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', 'T', 'J', 'Q', 'K', 'A']


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank}{self.suit}"

    def __repr__(self):
        return str(self)

    def __eq__(self, other):
        return self.rank == other.rank and self.suit == other.suit

    def __hash__(self):
        return hash((self.rank, self.suit))


def create_deck():
    return [Card(rank, suit) for rank in RANKS for suit in SUITS]


def draw_cards(deck, num):
    return random.sample(deck, num)


def card_from_str(card_str):
    return Card(card_str[0], card_str[1])
