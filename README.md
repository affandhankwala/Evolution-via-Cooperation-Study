## Introduction
Axelrod and Hamilton demonstrate in "The Evolution of Cooperation" that cooperation can emerge with self-interested individuals and persist without central control or genetic relatedness when interactions are iterated. Employing computer tournaments based on the Iterated Prisoner's Dilemma, they discovered that the straightforward Tit for Tat strategy-cooperate first, then mimic the opponent's previous move-outperformed more sophisticated strategies because it is transparent, punitive, and forbearing. Their results illustrate that conditional reciprocity renders long-term cooperation more lucrative than short-term exploitation, thus making the spread and stabilization of cooperative behavior possible in populations. This insight has bridged the divide between biology, social science, and politics by underpinning how cooperation emerges naturally from strategic self-interest. 


## Our work
We expanded on their tit for tat strategy and determine if some additional memory would allow for a change in strategy. The tit for tat strategy assumes that an organism only remembers the last move conducted by the other party and thus assumes limited memory. We created additional strategies that would remember more of the other party's last moves and behave according to them. The strategies we created include:
- Random: This strategy behaves randomly--as the name suggests. 
- All D: Always defect and attempt to blame the other party
- All C: Always cooperate and attempt to blame yourself
- Tit for tat: Do what the last action that the opponent did
- Forgiving: Only defect if the opponent defects n times in a row
- Aggressive: Defect if your opponent defects in the last n times. 
- Fair: Perform as per the other party's average last m times. 

## Results
Our research determined that the tit for tat strategy is still a dominant strategy but there may be some temporal aspects of retaliation. This was displayed by the fair, forgiving and all-C strategies performing better in longer games while retaliating strategies like all d and aggressive dropped off. 

For a full analysis on these results, navigate to the `Project` directory and click the powerpoint and the slide_notes.