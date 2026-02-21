#振り直しが残り2回の時点の最大期待値を求めるところまで行くファイル
#roll:振ること　hand:役　player's_dices:出目　dices:まあ適当に出目

import random
import itertools
import math

#player's_dice
dices= [1, 2, 3, 4, 5, 6]

# 部分出目パターンというやつ
def set_keep_pattern():
    all_keep_dices = []
    for i in range(0, 6):
        keep_dices_of_i = list(itertools.combinations_with_replacement(
            dices, i)) #[(1),...,(6)]とか[(1,1),...,(6,6)]とかキープを個数で分けた
        all_keep_dices.extend(keep_dices_of_i) #extendはappendと違うぞ
    return all_keep_dices  #all_keep_dices is [(),(1),...,(6),...]みたいな
#result = set_keep_pattern()
#print(len(result))

#{(部分出目,出目)：振り直し確率}って形のやつをつくる関数
def make_full_rolls(all_keep_dices):
    n_all = 1
    reroll_dices_prob_dict = {}
    for keep in all_keep_dices: #all_keep_dices is [(),(1),...,(6),...]。全部分出目を順番にとる
        #keepが部分出目
        reroll_count = 5 - len(keep) #振り直すサイコロの個数
        reroll_dices = list(itertools.combinations_with_replacement(
                            dices, reroll_count))
        #部分出目(1,2,3)があったらreroll_dices is [(1,1),(1,2),...]みたいな
        #(1,1),(1,2),...それぞれが出る確率を出したい
        for j in reroll_dices: #jが(1,1)とか(1,2)をとる.そのjから1,2,...,6の個数をカウントする。
            n_1 = math.factorial(j.count(1))
            n_2 = math.factorial(j.count(2))
            n_3 = math.factorial(j.count(3))
            n_4 = math.factorial(j.count(4))
            n_5 = math.factorial(j.count(5))
            n_6 = math.factorial(j.count(6))
            #あるさいころ五個の目の出る確率だったら(1/6)*5!/n1!n2!...n6!ってやつ
            n_all = n_1 * n_2 * n_3 * n_4 * n_5 * n_6
            r_d_prob = math.factorial(reroll_count) / n_all * (1/6)**reroll_count
            #これで振り直しで(1,3,4)とかが出る確率が出た
            #それを{(部分出目,出目)：振り直し確率}　ってまとめたい
            complete_dice = tuple(sorted(list(keep) + list(j)))  
            #keepは部分出目。そこに振り直しjを加えて出目に。sortedで昇べきに。賢い
            #tupleはキーになれるのでtuple化
            reroll_dices_prob_dict[(keep, complete_dice)] = r_d_prob
            #{(部分出目,出目)：振り直し確率}って形のやつ。なんとか[キー]＝valueで辞書に追加されてく。既にあるキーは上書き。
    return reroll_dices_prob_dict
#result=set_full_rolls(set_keep_pattern());print(result)
#print(set_full_rolls(set_keep_pattern()))
#result=set_full_rolls(set_keep_pattern());print(result)

#各出目パターンに対する点数の計算
from hand_roll_matrix import score_matrix, all_rolls, hands, calculate_score
def create_roll_hand_score_dict(all_rolls, hands):
    roll_hand_score_dict = {}
    for h_id, hand in enumerate(hands):
        for r_id, roll in enumerate(all_rolls):
            roll_hand_score_dict[(roll, hand)] = calculate_score(roll, hand)
    return roll_hand_score_dict


#出目からどういうキープが発生するかを求める関数(キープは32通り)
def make_32_keep_patterns(now_dices): #now_diceは今の出目を入れる変数
    #出目のサイコロ一個一個に対してキープするしないをやる。31=11111_(2)なので0と1で全パターン表現できるらしい
    all_keep_patterns = []
    for i in range(32): 
        keep = []
        for j in range(5):
            if (i >> j) & 1: #ビット演算というらしい。なんやこれ？
                keep.append(now_dices[j])
        all_keep_patterns.append(tuple(sorted(keep))) #32回動いて32通りのキープを入れてく。ところで何のソートだろうな。
    return list(set(all_keep_patterns)) #setにすることで同じキープパターンを消す



#振り直しが残り一回の時の最大の期待値を求める関数
reroll_dices_prob_dict = make_full_rolls(set_keep_pattern())
#振り直しが残り一回の出目を入れる変数。 出目が一回目の振り直しを経てここに入る
def max_ev_and_how_keep_when_one_reroll_left(now_dices): #一回振り直したらnow_diceにいれるかんじで
    keeps_from_now_dices = make_32_keep_patterns(now_dices)
    dices_from_each_keep_and_the_probs = {}
    for (keep, dices), prob in reroll_dices_prob_dict.items():
        if keep in keeps_from_now_dices:
            dices_from_each_keep_and_the_probs[(keep, dices)] = prob
    return dices_from_each_keep_and_the_probs
#

print(max_ev_and_how_keep_when_one_reroll_left(now_dices=[1,2,3,4,5]))


"""""   
    dices_from_each_keep_and_the_probs_list = []
    dices_from_each_keep_and_the_probs = {} 
    reroll_dices_prob_dict = make_full_rolls(set_keep_pattern()) #{(部分出目,出目)：振り直し確率}って形のやつ
    keep_from_now_dices = [] #今の出目からなりうるキープ３２通りを入れる
    for (keep, dices), reroll_dices_prob in reroll_dices_prob_dict.items(): #{(部分出目,出目)：振り直し確率}をばらす
        #(部分出目,出目)をばらす
        if tuple(sorted(now_dices)) == dices: #今の出目と同じ出目があったらその部分出目をとってけば３２個とれる
            keep_from_now_dices.append(keep) #部分出目を32個とってく
    for (keep, dices), reroll_dices_prob in reroll_dices_prob_dict.items(): #今度は、部分出目（キープ）と、そっから出得る出目をタプルにしたい。
        if keep in keep_from_now_dices:
            dices_from_each_keep_and_the_probs[(keep, dices)] = reroll_dices_prob
            dices_from_each_keep_and_the_probs_list.append(dices_from_each_keep_and_the_probs)
    return dices_from_each_keep_and_the_probs_list
"""""

print(max_ev_and_how_keep_when_one_reroll_left(now_dices=[1,2,3,4,5]))
#print(len(max_ev_and_how_keep_when_one_reroll_left(now_dices=[1,2,3,4,5])))
                



             



#出目からのキープパターンが出てるわけで、全部期待値計算できるようにしてからあとで出目のキープパターンを{(部分出目,出目):振り直し確率}から検索して、期待値出せばいいんじゃね？
#出目生成する、出目から全キープ(全キープも含めて)期待値計算する、振り直して、また全キープ期待値計算する、んで振り直して出目確定。
#俺が出目打ち込んで、こういう出目の時これが最適やでって教えてくれるように。
  
            

                
