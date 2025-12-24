from constants import STRATEGIES, NUM_PLAYERS
import matplotlib.pyplot as plt

def create_strategy_dictionary() -> dict:
    strategy_results = {}
    for strat1 in STRATEGIES:
        strategy_results[strat1] = {}
        for strat2 in STRATEGIES:
            strategy_results[strat1][strat2] = {}
            for p in range(NUM_PLAYERS):
                strategy_results[strat1][strat2][p] = []
    return strategy_results

def average(l: list):
    return sum(l)/len(l)

def process_results(strategy_results: dict, debug: bool = False):
    strat_rewards = {}
    for i in range(len(STRATEGIES)):
        for j in range(i, len(STRATEGIES)):
            strat1, strat2 = STRATEGIES[i], STRATEGIES[j]
            strat1_total_reward = sum(strategy_results[strat1][strat2][0])
            strat2_total_reward = sum(strategy_results[strat2][strat1][1])
            if debug: print(strat1 +" versus "+strat2+": "+str(strat1_total_reward)+" : "+str(strat2_total_reward))
            if strat1 in strat_rewards:
                strat_rewards[strat1].append(strat1_total_reward)
            else:
                strat_rewards[strat1] = [strat1_total_reward]
            if strat2 in strat_rewards:
                strat_rewards[strat2].append(strat2_total_reward)
            else:
                strat_rewards[strat2] = [strat2_total_reward]
    average_strat_rewards = []
    for strat, reward_list in strat_rewards.items():
        if debug: print("Average "+strat+" Reward: "+str(average(reward_list)))
        average_strat_rewards.append(average(reward_list))
    return average_strat_rewards

def plot_results(ep_avg_strat_rewards: list):
    for i in range(len(STRATEGIES)):
        strat_name = STRATEGIES[i]
        x = []
        y = []
        for l in range(len(ep_avg_strat_rewards)):
            y.append(ep_avg_strat_rewards[l][i])
        print(
            strat_name + 
            " Low " + str(min(y)) +
            " High " + str(max(y)) +
            " Avg " + str(average(y))
        )
        plt.plot(list(range(len(y))), y, label=strat_name)
    plt.title ("Average Reward Per Strategy")
    plt.xlabel("Episode")
    plt.ylabel("Reward")
    plt.legend()
    plt.savefig("Code/plots/all_strats.png")
        