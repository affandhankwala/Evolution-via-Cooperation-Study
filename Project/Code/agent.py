from strategy import Strategy

class Agent():
    def __init__(self, strategy_name: str):
        self.strategy = Strategy(strategy_name)
        self.past_moves = []
        self.opponent = None
        self.rewards_list = []
    
    def set_opponent(self, opponent):
        self.opponent = opponent
    
    def play_turn(self) -> str:
        if not self.opponent:
            raise Exception("Opponent not set")
        move = self.strategy.next_move(self, self.opponent)
        self.past_moves.append(move)
        return move
