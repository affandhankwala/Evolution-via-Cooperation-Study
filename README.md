# Evolution via Cooperation Study

A simulation study of the **Iterated Prisoner's Dilemma (IPD)** that revisits Axelrod and Hamilton's
*"The Evolution of Cooperation"* and asks whether giving agents more memory of an opponent's past
behaviour changes which strategies thrive.

## Introduction

Axelrod and Hamilton demonstrated that cooperation can emerge among self-interested individuals and
persist without central control or genetic relatedness, provided interactions are *iterated*. Using
computer tournaments based on the Iterated Prisoner's Dilemma, they found that the simple **Tit for Tat**
strategy — cooperate first, then mirror the opponent's previous move — outperformed more sophisticated
strategies because it is transparent, punitive, and forgiving. Their results show that conditional
reciprocity makes long-term cooperation more profitable than short-term exploitation, allowing
cooperative behaviour to spread and stabilize across a population.

## Our Work

Tit for Tat assumes an organism only remembers the opponent's single most recent move. We extend the
study by giving agents deeper memory and testing whether reacting to a longer history of moves changes
the outcome. The strategies implemented are:

| Strategy        | Behaviour |
|-----------------|-----------|
| **Random**      | Cooperates or defects at random. |
| **Always-D**    | Always defects. |
| **Always-C**    | Always cooperates. |
| **Tit for Tat** | Repeats the opponent's last move (cooperates first). |
| **Forgiving**   | Only defects if the opponent defects `MEMORY` times in a row. |
| **Aggressive**  | Defects if the opponent defected at all within the last `MEMORY` moves. |
| **Fair**        | Plays according to the opponent's majority behaviour over the last `RUNNING_AVERAGE_DEPTH` moves. |

Every strategy plays a round-robin tournament against every other strategy (and itself) across multiple
episodes. Rewards follow the standard Prisoner's Dilemma payoff matrix (temptation > mutual cooperation >
mutual defection > sucker), and per-strategy average rewards are aggregated and plotted.

## Results

Tit for Tat remains a dominant strategy, but the experiments reveal a **temporal aspect to retaliation**:
the more forgiving / cooperative strategies (Fair, Forgiving, Always-C) tend to perform better in longer
games, while purely retaliatory strategies (Always-D, Aggressive) drop off over time.

For the full analysis, see the PowerPoint (`Project/Project_PPT.pptx`) and `Project/slide_notes.docx`.
The reference paper is included as `Project/Axelrod_Evolution_Cooperation_Nature.pdf`.

## Repository Structure

```
Evolution-via-Cooperation-Study/
├── README.md
└── Project/
    ├── Axelrod_Evolution_Cooperation_Nature.pdf   # Reference paper
    ├── Project_PPT.pptx                            # Results presentation
    ├── slide_notes.docx                            # Presentation notes
    ├── averages.xlsx                               # Tabulated results
    └── src/
        ├── main.py          # Entry point: runs the round-robin tournament
        ├── agent.py         # Agent holding a strategy and reward history
        ├── strategy.py      # All strategy decision logic
        ├── constants.py     # Payoffs, strategy list, memory depths, episode count
        ├── results.py       # Result aggregation and plotting
        └── plots/           # Generated reward plots
```

## Running the Simulation

```bash
cd Project/src
python main.py
```

Tournament parameters (number of episodes, moves per game, payoff values, and memory depths) can be
adjusted in `constants.py`. Plots are written to `Project/src/plots/`.

### Requirements

- Python 3
- `matplotlib`
