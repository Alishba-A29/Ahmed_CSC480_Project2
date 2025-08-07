#Alishba Ahmed
from itertools import combinations
from collections import Counter
#Ranking
HAND_RANKS = {
    "high_card": 0,
    "one_pair": 1,
    "two_pair": 2,
    "three_of_a_kind": 3,
    "straight": 4,
    "flush": 5,
    "full_house": 6,
    "four_of_a_kind": 7,
    "straight_flush": 8
}

RANK_ORDER = '23456789TJQKA'
RANK_VALUES = {r: i for i, r in enumerate(RANK_ORDER)}


def evaluate_hand(cards):
    best_rank = (-1, [])

    for combo in combinations(cards, 5):
        rank = score_five_card_hand(combo)
        if rank > best_rank:
            best_rank = rank

    return best_rank  # Tuple: (rank_type, [rank values for tiebreakers])


def score_five_card_hand(hand):
    ranks = sorted([card.rank for card in hand], key=lambda r: RANK_VALUES[r], reverse=True)
    suits = [card.suit for card in hand]

    rank_counts = Counter(ranks)
    rank_freq = sorted(rank_counts.items(), key=lambda x: (-x[1], -RANK_VALUES[x[0]]))
    counts = [cnt for _, cnt in rank_freq]
    values = [RANK_VALUES[r] for r, _ in rank_freq]

    is_flush = len(set(suits)) == 1
    is_straight, straight_high = detect_straight(ranks)

    if is_flush and is_straight:
        return (8, [straight_high])  # Straight flush
    elif counts == [4, 1]:
        return (7, values)  # Four of a kind
    elif counts == [3, 2]:
        return (6, values)  # Full house
    elif is_flush:
        return (5, values)  # Flush
    elif is_straight:
        return (4, [straight_high])  # Straight
    elif counts == [3, 1, 1]:
        return (3, values)  # Three of a kind
    elif counts == [2, 2, 1]:
        return (2, values)  # Two pair
    elif counts == [2, 1, 1, 1]:
        return (1, values)  # One pair
    else:
        return (0, values)  # High card


def detect_straight(ranks):
    unique = sorted(set(RANK_VALUES[r] for r in ranks), reverse=True)

    if len(unique) < 5:
        return False, None  # Not enough unique cards for a straight

    for i in range(len(unique) - 4):
        window = unique[i:i + 5]
        if window[0] - window[4] == 4:
            return True, window[0]

    # Handle A-2-3-4-5 ("wheel")
    if set(['A', '2', '3', '4', '5']).issubset(set(ranks)):
        return True, RANK_VALUES['5']

    return False, None
