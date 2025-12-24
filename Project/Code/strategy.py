from constants import (
    COOPERATE, DEFECT, MEMORY,
    RUNNING_AVERAGE_DEPTH
)
import random


class Strategy:
    def __init__(self, strategy_name: str):
        self.strategy_name = strategy_name

    def _check_first_move(self, player) -> bool:
        if len(player.past_moves) == 0: return True
        return False
    
    def _count_defects_in_last_n_moves(self, opponent, n: int) -> int:
        last_n_moves = list(opponent.past_moves[:-n])
        defect_count = last_n_moves.count(DEFECT)
        return defect_count
   
    def next_move(self, player, opponent) -> str:
        if self.strategy_name == "Random": 
            return random.choice([DEFECT, COOPERATE])
        if self.strategy_name == "Always-D":
            return DEFECT
        if self.strategy_name == "Always-C":
            return COOPERATE
        if self.strategy_name == "Tit for tat":
            if self._check_first_move(player): return COOPERATE
            if self._count_defects_in_last_n_moves(opponent, 1): return DEFECT
            return COOPERATE
        if self.strategy_name == "Forgiving":
            if self._check_first_move(player): return COOPERATE
            if self._count_defects_in_last_n_moves(opponent, MEMORY) == MEMORY: return DEFECT
            return COOPERATE
        if self.strategy_name == "Aggressive":
            if self._check_first_move(player): return DEFECT
            if self._count_defects_in_last_n_moves(opponent, MEMORY) > 0: return DEFECT
            return COOPERATE
        if self.strategy_name == "Fair":
            if self._check_first_move(player): return random.choice([DEFECT, COOPERATE])
            defects_in_moves = self._count_defects_in_last_n_moves(opponent, RUNNING_AVERAGE_DEPTH)
            if defects_in_moves > RUNNING_AVERAGE_DEPTH - defects_in_moves: return DEFECT
            return COOPERATE