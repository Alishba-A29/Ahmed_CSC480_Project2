# Alishba Ahmed
from mcts_node import MCTSNode
from card_utils import create_deck, draw_cards
from hand_evaluator import evaluate_hand

SIMULATION_LIMIT = 1000  # Total simulations at root

def mcts_win_probability(your_hand):
    deck = create_deck()
    deck = [card for card in deck if card not in your_hand]

    root = MCTSNode(state=your_hand.copy(), parent=None, player='root')
    root.setup_untried(deck)

    for _ in range(SIMULATION_LIMIT):
        node = root
        state = your_hand.copy()

        # --- SELECTION ---
        while not node.untried and node.children:
            node = node.select_child()
            state = node.state.copy()

        # --- EXPANSION ---
        if node.untried:
            node = node.expand()
            state = node.state.copy()

        # --- SIMULATION ---
        result = simulate_random_game(your_hand, state)

        # --- BACKPROPAGATION ---
        while node is not None:
            node.update(result)
            node = node.parent

    return root.wins / root.visits if root.visits > 0 else 0.0


def simulate_random_game(your_hand, partial_state):
    used = set(your_hand + partial_state)
    deck = [card for card in create_deck() if card not in used]

    remaining = 7 - len(partial_state)
    simulation_cards = draw_cards(deck, remaining)
    all_known = partial_state + simulation_cards

    opp_hand = simulation_cards[:2]
    board = simulation_cards[2:]

    your_full = your_hand + board
    opp_full = opp_hand + board

    your_score = evaluate_hand(your_full)
    opp_score = evaluate_hand(opp_full)

    return 1 if your_score > opp_score else 0.5 if your_score == opp_score else 0

