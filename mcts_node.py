#Alishba Ahmed
import math
from itertools import combinations
import random
from card_utils import create_deck

class MCTSNode:
    def __init__(self, state, parent=None, player=None):
        self.state = state  # known cards so far
        self.parent = parent
        self.children = {}  # move → child node
        self.wins = 0
        self.visits = 0
        self.untried = []  # moves not tried yet
        self.player = player  # 'opp', 'flop', 'turn', 'river'

    def ucb1(self, c=math.sqrt(2)):
        if self.visits == 0:
            return float('inf')
        return (self.wins / self.visits) + c * math.sqrt(math.log(self.parent.visits) / self.visits)

    def select_child(self):
        return max(self.children.values(), key=lambda child: child.ucb1())

    def expand(self):
        move = self.untried.pop()
        new_state = self.state + list(move)
        next_player = self.next_player()
        child = MCTSNode(new_state, parent=self, player=next_player)

        # Filter out used cards
        used = set(new_state)
        remaining_deck = [card for card in create_deck() if card not in used]

        # Setup untried children if more stages remain
        if next_player:
            child.setup_untried(remaining_deck)

        self.children[tuple(move)] = child
        return child

    def next_player(self):
        if self.player == 'root':
            return 'opp'
        elif self.player == 'opp':
            return 'flop'
        elif self.player == 'flop':
            return 'turn'
        elif self.player == 'turn':
            return 'river'
        else:
            return None

    def update(self, result):
        self.visits += 1
        self.wins += result  # 1 if we win, 0 if we lose or 0.5 for tie

    def setup_untried(self, deck):

        if self.player == 'opp':
            count = 2
        elif self.player == 'flop':
            count = 3
        elif self.player == 'turn' or self.player == 'river':
            count = 1
        else:
            self.untried = []
            return

        max_samples = 100
        all_combos = list(combinations(deck, count))
        random.shuffle(all_combos)
        self.untried = all_combos[:max_samples]
