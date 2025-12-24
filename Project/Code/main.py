from agent import Agent
from constants import (
    STRATEGIES, MAX_MOVES, DEFECT, 
    COOPERATE, TEMPTATION_REWARD, 
    COOPERATE_REWARD, DEFECT_REWARD, 
    SUCKER_REWARD, EPISODES
)
from results import create_strategy_dictionary, process_results, plot_results

def start_game(agent_1: Agent, agent_2: Agent) -> None:
    agent_1.set_opponent(agent_2)
    agent_2.set_opponent(agent_1)

def determine_rewards(agent_1_move: str, agent_2_move: str) -> tuple:
    if agent_1_move == COOPERATE:
        if agent_2_move == COOPERATE:
            return COOPERATE_REWARD, COOPERATE_REWARD
        return SUCKER_REWARD, TEMPTATION_REWARD
    else:
        if agent_2_move == COOPERATE:
            return TEMPTATION_REWARD, SUCKER_REWARD
        return DEFECT_REWARD, DEFECT_REWARD

def play_game():
    current_episode = 0
    episode_average_strat_rewards = []
    while current_episode < EPISODES:
        results_dictionary = create_strategy_dictionary()
        for i in range(len(STRATEGIES)):
            for j in range(i, len(STRATEGIES)):
                strat1 = STRATEGIES[i]
                strat2 = STRATEGIES[j]
                agent_1 = Agent(strategy_name=strat1)
                agent_2 = Agent(strategy_name=strat2)
                agent_1_ind, agent_2_ind = 0, 1
                start_game(agent_1, agent_2)
                moves = 0
                while moves < MAX_MOVES:
                    agent_1_move = agent_1.play_turn()
                    agent_2_move = agent_2.play_turn()
                    agent_1_reward, agent_2_reward = determine_rewards(agent_1_move, agent_2_move)
                    agent_1.rewards_list.append(agent_1_reward)
                    agent_2.rewards_list.append(agent_2_reward)
                    moves += 1
                # Store both strategies
                results_dictionary[strat1][strat2][agent_1_ind] = agent_1.rewards_list
                results_dictionary[strat2][strat1][agent_2_ind] = agent_2.rewards_list
        
        # Process results
        episode_average_strat_rewards.append(process_results(results_dictionary))
        current_episode += 1
    # Plot results
    plot_results(episode_average_strat_rewards)

play_game()


