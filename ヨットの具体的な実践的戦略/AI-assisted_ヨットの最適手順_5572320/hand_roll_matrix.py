import numpy as np
import random
import itertools
from collections import Counter

hands = ["ACE", "DEUCE", "TRAY", "FOUR", "FIVE", "SIX","CHOICE",
        "FOUR_DICE", "FULL_HOUSE", "S_STRAIGHT", "B_STRAIGHT", "YACHT"]

#roll = random.randint(1, 6)

def score_ace(roll): return roll.count(1)*1
def score_deuce(roll): return roll.count(2)*2
def score_tray(roll): return roll.count(3)*3
def score_four(roll): return roll.count(4)*4
def score_five(roll): return roll.count(5)*5
def score_six(roll): return roll.count(6)*6
def score_choice(roll):
    return sum(list(roll.count(i)*i for i in range(1, 7)))
def score_four_dice(roll):
    for i in range(1,7):    
        if roll.count(i) >= 4:
            return sum(list(roll.count(i)*i for i in range(1, 7)))
        else:
            return 0
def score_full_house(roll):
    counts = Counter(roll).values()
    if (3 in counts and 2 in counts) or counts == 5:
        return sum(roll)
    else:
        return 0
def score_s_straight(roll):
    if {1, 2, 3, 4} <= set(roll) or {2, 3, 4, 5} <= set(roll) or {3, 4, 5, 6} <= set(roll):
        return 15
    else:
        return 0
def score_b_straight(roll):    
    return 30 if any(sub <= set(roll) for sub in [{1, 2, 3, 4 ,5}, {2, 3, 4, 5, 6}]) else 0
def score_yacht(roll):
    if len(set(roll)) == 1: 
        return 50
    else:
        return 0

SCORE_FUNCS = {
    "ACE": score_ace,
    "DEUCE": score_deuce,
    "TRAY": score_tray,
    "FOUR": score_four,
    "FIVE": score_five,
    "SIX": score_six,
    "CHOICE": score_choice,
    "FOUR_DICE": score_four_dice,
    "FULL_HOUSE": score_full_house,
    "S_STRAIGHT": score_s_straight,
    "B_STRAIGHT": score_b_straight,
    "YACHT": score_yacht
}
#スコア計算する関数
def calculate_score(roll, hand):
    return SCORE_FUNCS[hand](roll)
# a=list(random.randint(1,6) for i in range(5));b=random.choice(hands);print(a);print(b);print(calculate_score(a,b))

all_rolls = list(itertools.combinations_with_replacement([
    1, 2, 3, 4, 5, 6], 5))
# print(all_rolls)

score_matrix = np.zeros((len(hands), len(all_rolls)))
#print(score_matrix)

for h_id, hand in enumerate(hands):
    for r_id, roll in enumerate(all_rolls):
        score_matrix[h_id, r_id] = calculate_score(roll, hand)
#print(score_matrix)