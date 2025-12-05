import numpy as np
from random import *
import matplotlib.pyplot as plt

plt.rc('font', size=14)        # 기본 폰트 크기
plt.rc('axes', labelsize=14)   # x,y축 label 폰트 크기
plt.rc('xtick', labelsize=14)  # x축 눈금 폰트 크기
plt.rc('ytick', labelsize=14)  # y축 눈금 폰트 크기
plt.rc('legend', fontsize=12)  # 범례 폰트 크기
plt.rc('figure', titlesize=18)

Total_points = {'Ace' :-1, 'Twos': -1, 'Threes':-1, 'Fours': -1, 'Fives': -1, 'Sixes': -1,
                'Three-kinds': -1, 'Four-kinds': -1, 'Full-house': -1, 'small-st': -1, 'large-st': -1,
                'Yahtzee': -1, 'Chance': -1}

def roll_dice(result, k):
    if k == 0:
        for i in range(0,5):
            result[i] = randint(1,6)
    else:
        for i in k:
            result[i] = randint(1, 6)
    return result

def score(result):
    scores = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    list.sort(result)
    for i in result:
        if i == 1:
            scores[0]=scores[0]+1
        elif i == 2:
            scores[1] = scores[1] + 2
        elif i==3:
            scores[2] = scores[2] + 3
        elif i==4:
            scores[3] = scores[3]+4
        elif i==5:
            scores[4] = scores[4]+5
        elif i==6:
            scores[5] = scores[5]+6

    if result[0] == result[1] == result[2] == result[3] == result[4]:
        scores[11] = 50
    elif result[0] == result[1] == result[2] == result[3]:
        scores[7] = np.sum(result)  # Fours
    elif result[1] == result[2] == result[3] == result[4]:
        scores[7] = np.sum(result)  # Fours
    elif result[0] == result[1] == result[2]:
        if result[3] == result[4]:
            scores[8] = 25
        else:
            scores[6] = np.sum(result)  # Threes
    elif result[1] == result[2] == result[3]:
        scores[6] = np.sum(result)  # Threes
    elif result[2] == result[3] == result[4]:
        if result[0] == result[1]:
            scores[8] = 25
        else:
            scores[6] = np.sum(result)

    if 3 in result:
        if 4 in result:
            if 5 in result:
                if 2 in result:
                    if 6 in result:
                        scores[10] = 40
                    elif 1 in result:
                        scores[10] = 40
                    else:
                        scores[9] = 35
                else:
                    if 6 in result:
                        scores[9] = 35
            else:
                if 1 in result:
                    if 2 in result:
                        scores[9] = 35


    scores[12] = np.sum(result)
    return scores

def random_strategy_run(n, result):
    iter_score = np.zeros(n)
    yahtzee_count = np.zeros(n)
    for iter in range(0, n):
        yahtzee = 0
        Total_points = {'Ace': -1, 'Twos': -1, 'Threes': -1, 'Fours': -1, 'Fives': -1, 'Sixes': -1,
                        'Three-kinds': -1, 'Four-kinds': -1, 'Full-house': -1, 'small-st': -1, 'large-st': -1,
                        'Yahtzee': -1, 'Chance': -1}
        for episode in range(0, 13):
            result = roll_dice(result, 0)
            scores = score(result)
            if scores[11] > 0:
                yahtzee = yahtzee + 1
            for i, j in enumerate(Total_points):
                if Total_points[j] > -1:
                    scores[i] = 0
            ind = scores.index(max(scores))
            for i, j in enumerate(Total_points):
                if i == ind:
                    Total_points[j]= scores[i]

        for i in Total_points:
            if Total_points[i] == -1:
                Total_points[i] = 0
        if Total_points['Ace'] + Total_points['Twos'] + Total_points['Threes'] + Total_points['Fours'] + Total_points['Fives'] + Total_points['Sixes'] > 62:
            iter_score[iter] = iter_score[iter] + 35
        if yahtzee > 1:
            iter_score[iter] = iter_score[iter] + 100 * (yahtzee-1)
        iter_score[iter] = iter_score[iter] + sum(Total_points.values())
        yahtzee_count[iter] = yahtzee
    return iter_score, yahtzee_count

def max_assign(scores, Total_points, episode):
    if Total_points['Ace'] > 0 and Total_points['Twos'] > 0 and Total_points['Threes'] > 0 and Total_points['Fours'] > 0 and Total_points['Fives'] > 0 and Total_points['Sixes'] > 0:
        if Total_points['Chance'] == -1:
            if scores[12] == max(scores):
                Total_points['Chance'] = scores[12]
    if scores[0] == 0 and 0 == scores[1] and scores[2] == 0 and scores[3] == 0 and scores[4] == 0 and scores[5] == 0:
        if Total_points['Chance'] == -1 and scores[12] == max(scores):
            Total_points['Chance'] = scores[12]
    if episode > 9:
        if Total_points['Chance'] == -1 and scores[12] == max(scores):
            Total_points['Chance'] = scores[12]
    if episode == 12:
        if Total_points['Chance'] == -1:
            Total_points['Chance'] = scores[12]
            if scores[12] != max(scores):
                ind = scores.index(max(scores))

    scores1 = scores.copy()
    for i, j in enumerate(Total_points):
        if Total_points[j] == -1:
            scores1[i] = scores[i]
        else:
            scores1[i] = 0
    scores1 = scores[:-1]
    ind = scores.index(max(scores1))
    for i, j in enumerate(Total_points):
        if i == ind:
            if Total_points[j] == -1:
                Total_points[j] = scores[i]
                break
            else:
                break
    return Total_points

def determine_same_numbers(scores, result, Total_points, yahtzee, episode):  # scores[0]~[7] 결정하는 것.
    for i in range(1, 7):
        if scores[i - 1] == 5 * i: # 야찌
            yahtzee = yahtzee + 1
            a = int(np.sum(result) / 5)
            for i, j in enumerate(Total_points):
                if i == a - 1:
                    if Total_points[j] == -1 and a > 4:
                        Total_points[j] = scores[a - 1]
                        break
                    elif Total_points['Yahtzee'] == -1:
                        Total_points['Yahtzee'] = 50
                        break
                    else:
                        Total_points = max_assign(scores, Total_points, episode)
                        break
# 평택지제 여기까지 했음.

            #if Total_points['Yahtzee'] == -1:
                #Total_points['Yahtzee'] = scores[11]
            #else:
                #for k, j in enumerate(Total_points):
                    #if k == i - 1:
                        #if Total_points[j] == -1:
                            #Total_points[j] = scores[i - 1]
                            #break
                        #else:
                            #Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
                            #break
        elif scores[8] > 0 and Total_points['Full-house'] == -1:
            Total_points['Full-house'] = scores[8]
            break

        else:
            if scores[i-1] > 2*i or scores[i-1] == 2*i:
                a = []
                for p, q in enumerate(result):
                    if q != i:
                        a.append(p)
                result = roll_dice(result, a)  # 두번째 주사위
                scores = score(result)
                if scores[11] > 0:  # 야찌
                    yahtzee = yahtzee + 1
                    if Total_points['Yahtzee'] == -1:
                        Total_points['Yahtzee'] = scores[11]
                        break
                    else:
                        for k, j in enumerate(Total_points):
                            if k == i-1:
                                if Total_points[j] == -1:
                                    Total_points[j] = scores[i - 1]
                                    break
                                else:
                                    Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
                                    break

                elif scores[8] > 0 and Total_points['Full-house'] == -1:  # 풀하우스
                    Total_points['Full-house'] = scores[8]
                    break
                else:
                    a = []
                    if scores[i-1] > 2*i:
                        for p, q in enumerate(result):
                            if q != i:
                                a.append(p)
                        result = roll_dice(result, a)  # 세번째 주사위
                        scores = score(result)
                        if scores[11] > 0:  # 야찌
                            yahtzee = yahtzee + 1
                            a = int(np.sum(result) / 5)
                            for i, j in enumerate(Total_points):
                                if i == a - 1:
                                    if Total_points[j] == -1 and a > 4:
                                        Total_points[j] = scores[a - 1]
                                        break
                                    elif Total_points['Yahtzee'] == -1:
                                        Total_points['Yahtzee'] = 50
                                        break
                                    else:
                                        Total_points = max_assign(scores, Total_points, episode)
                                        break

                            #if Total_points['Yahtzee'] == -1:
                            #    Total_points['Yahtzee'] = scores[11]
                            #    break
                            #else:
                            #    for k, j in enumerate(Total_points):
                            #        if k == i - 1:
                            #            if Total_points[j] == -1:
                            #                Total_points[j] = scores[i - 1]
                            #                break
                            #            else:
                            #                Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
                            #                break

                        elif scores[i-1] == 3*i:
                            for k, j in enumerate(Total_points):
                                if k == i-1:
                                    if scores[8] > 0 and Total_points['Full-house'] == -1:
                                        Total_points['Full-house'] = scores[8]
                                        break
                                    elif scores[8] ==0:
                                        if Total_points[j] == -1:
                                            Total_points[j] = scores[i-1]
                                            break
                                        elif Total_points[j] > -1 and Total_points['Three-kinds'] == -1:
                                            Total_points['Three-kinds'] = scores[6]
                                            break
                                        else:
                                            Total_points = max_assign(scores, Total_points, episode)
                                            break

                        elif scores[i-1] == 4*i:
                            for k, j in enumerate(Total_points):
                                if k == i-1:
                                    if Total_points[j] == -1:
                                        Total_points[j] = scores[i-1]
                                        break
                                    elif Total_points[j] > -1 and Total_points['Four-kinds'] == -1:
                                        Total_points['Four-kinds'] = scores[7]
                                        break
                                    else:
                                        Total_points = max_assign(scores, Total_points, episode)
                                        break

                        elif scores[8] > 0 and Total_points['Full-house'] == -1:
                            Total_points['Full-house'] = scores[8]
                            break
                        else:
                            Total_points = max_assign(scores, Total_points, episode)
                            break
                    elif scores[i - 1] == 2 * i:
                        for k, j in enumerate(Total_points):
                            if k == i - 1:
                                if Total_points[j] == -1:
                                    Total_points[j] = scores[i - 1]
                                    break
                                else:
                                    Total_points = max_assign(scores, Total_points, episode)
                                    break
    return Total_points, yahtzee

def determine_same_numbers2(scores, result, Total_points, yahtzee, episode):
    for i in range(1, 7):
        if scores[i - 1] == 5 * i: # 야찌
            yahtzee = yahtzee + 1
            a = int(np.sum(result) / 5)
            for i, j in enumerate(Total_points):
                if i == a - 1:
                    if Total_points[j] == -1 and a > 4:
                        Total_points[j] = scores[a - 1]
                        break
                    elif Total_points['Yahtzee'] == -1:
                        Total_points['Yahtzee'] = 50
                        break
                    else:
                        Total_points = max_assign(scores, Total_points, episode)
                        break
            #if Total_points['Yahtzee'] == -1:
            #    Total_points['Yahtzee'] = scores[11]
            #    break
            #else:
            #    for k, j in enumerate(Total_points):
            #        if k == i - 1:
            #            if Total_points[j] == -1:
            #                Total_points[j] = scores[i - 1]
            #                break
            #            else:
            #                Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
            #                break
        elif scores[8] > 0 and Total_points['Full-house'] == -1:
            Total_points['Full-house'] = scores[8]
            break
        else:
            if scores[i-1] == 4*i:
                a = []
                for p, q in enumerate(result):
                    if q != i:
                        a.append(p)
                result = roll_dice(result, a)  # 세번째 주사위
                scores = score(result)
                if scores[11] > 0:
                    yahtzee = yahtzee + 1
                    a = int(np.sum(result) / 5)
                    for i, j in enumerate(Total_points):
                        if i == a - 1:
                            if Total_points[j] == -1 and a > 4:
                                Total_points[j] = scores[a - 1]
                                break
                            elif Total_points['Yahtzee'] == -1:
                                Total_points['Yahtzee'] = 50
                                break
                            else:
                                Total_points = max_assign(scores, Total_points, episode)
                                break
                    """
                    if Total_points['Yahtzee'] == -1:
                        Total_points['Yahtzee'] = scores[11]
                        break
                    else:
                        for k, j in enumerate(Total_points):
                            if k == i - 1:
                                if Total_points[j] == -1:
                                    Total_points[j] = scores[i - 1]
                                    break
                                else:
                                    Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
                                    break
                    """
                elif Total_points['Four-kinds'] == -1:
                    Total_points['Four-kinds'] = scores[7]
                    break
                else:
                    for k, j in enumerate(Total_points):
                        if k == i - 1:
                            if Total_points[j] == -1:
                                Total_points[j] = scores[i - 1]
                                break

            elif scores[i-1] == 3*i:
                a = []
                for p, q in enumerate(result):
                    if q != i:
                        a.append(p)
                result = roll_dice(result, a)  # 세번째 주사위
                scores = score(result)
                if scores[11] > 0:
                    yahtzee = yahtzee + 1
                    a = int(np.sum(result) / 5)
                    for i, j in enumerate(Total_points):
                        if i == a - 1:
                            if Total_points[j] == -1 and a > 4:
                                Total_points[j] = scores[a - 1]
                                break
                            elif Total_points['Yahtzee'] == -1:
                                Total_points['Yahtzee'] = 50
                                break
                            else:
                                Total_points = max_assign(scores, Total_points, episode)
                                break
                    """
                    if Total_points['Yahtzee'] == -1:
                        Total_points['Yahtzee'] = scores[11]
                        break
                    else:
                        Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
                        break
                    """
                elif scores[8] > 0 and Total_points['Full-house'] == -1:
                    Total_points['Full-house'] = scores[8]
                    break
                elif scores[6] >0 and Total_points['Three-kinds'] == -1:
                    Total_points['Three-kinds'] = scores[6]
                    break
                else:
                    for k, j in enumerate(Total_points):
                        if k == i - 1:
                            if Total_points[j] == -1:
                                Total_points[j] = scores[i - 1]
                                break
                            else:
                                Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
                                break

            elif scores[i - 1] == 2 * i:
                a = []
                for p, q in enumerate(result):
                    if q != i:
                        a.append(p)
                result = roll_dice(result, a)  # 세번째 주사위
                scores = score(result)
                if scores[11] > 0:
                    yahtzee = yahtzee + 1
                    a = int(np.sum(result) / 5)
                    for i, j in enumerate(Total_points):
                        if i == a - 1:
                            if Total_points[j] == -1 and a > 4:
                                Total_points[j] = scores[a - 1]
                                break
                            elif Total_points['Yahtzee'] == -1:
                                Total_points['Yahtzee'] = 50
                                break
                            else:
                                Total_points = max_assign(scores, Total_points, episode)
                                break
                    """
                    if Total_points['Yahtzee'] == -1:
                        Total_points['Yahtzee'] = scores[11]
                        break
                    else:
                        Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
                        break
                    """
                elif scores[8] > 0 and Total_points['Full-house'] == -1:
                    Total_points['Full-house'] = scores[8]
                    break
                elif scores[6] > 0 and Total_points['Three-kinds'] == -1:
                    Total_points['Three-kinds'] = scores[6]
                    break
                else:
                    for k, j in enumerate(Total_points):
                        if k == i - 1:
                            if Total_points[j] == -1:
                                Total_points[j] = scores[i - 1]
                                break
                            else:
                                Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
                                break

            elif scores[9] > 0:
                if scores[10] > 0:
                    if Total_points['large-st'] == -1:
                        Total_points['large-st'] = scores[10]
                        break
                    elif Total_points['large-st'] > -1 and Total_points['small-st'] == -1:
                        Total_points['small-st'] = scores[9]
                        break
                    elif Total_points['small-st'] > -1 and Total_points['large-st'] > -1:
                        Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
                        break
                else:
                    if Total_points['small-st'] == -1:
                        Total_points['small-st'] = scores[9]
                        break
                    else:
                        Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
                        break
            else:
                Total_points = max_assign(scores, Total_points, episode)  # arbitrarily assign the score
                break
    return Total_points, yahtzee

def find_unnecessary_index(a, result):
    result1 = result.copy()
    ind=[]
    for i, j in enumerate(result):
        for k in a:
            if result1[i] == k:
                result1[i] = -1
                a.remove(k)
    for i in range(len(result)):
        if result1[i] > 0:
            ind.append(i)
    return ind

def small_straight(scores, result, Total_points, yahtzee, episode):
    if Total_points['large-st'] > -1 and Total_points['small-st'] > -1:
        result = roll_dice(result, 0)  # 두번째 주사위
        scores = score(result)
        Total_points, yahtzee = determine_same_numbers2(scores, result, Total_points, yahtzee, episode)

    elif scores[10] > 0:
        if Total_points['large-st'] == -1:
            Total_points['large-st'] = scores[10]
        elif Total_points['large-st'] > -1 and Total_points['small-st'] == -1:
            Total_points['small-st'] = scores[9]

    elif scores[10] == 0 and scores[9] > 0:
        if Total_points['large-st'] > -1 and Total_points['small-st'] == -1:
            Total_points['small-st'] = scores[9]

        elif Total_points['large-st'] == -1:
            a = [1, 2, 3, 4]
            k = find_unnecessary_index(a, result)
            if len(k) == 1:
                result = roll_dice(result, k)  # 두번째 주사위
                scores = score(result)
                if scores[10] > 0:
                    Total_points['large-st'] = scores[10]
                else:
                    result = roll_dice(result, k)  # 세번째 주사위
                    scores = score(result)
                    if scores[10] > 0:
                        Total_points['large-st'] = scores[10]
                    elif scores[9] > 0 and scores[10] == 0:
                        Total_points['small-st'] = scores[9]
            elif len(k) == 2:
                a = [2, 3, 4, 5]
                k = find_unnecessary_index(a, result)  # 두번째 주사위
                result = roll_dice(result, k)
                scores = score(result)
                if scores[10] > 0:
                    Total_points['large-st'] = scores[10]
                else:
                    result = roll_dice(result, k)  # 세번째 주사위
                    scores = score(result)
                    if scores[10] > 0:
                        Total_points['large-st'] = scores[10]
                    elif scores[9] > 0 and scores[10] == 0:
                        Total_points['small-st'] = scores[9]
            elif len(k) == 3:
                a = [3, 4, 5, 6]
                k = find_unnecessary_index(a, result)  # 두번째 주사위
                result = roll_dice(result, k)
                scores = score(result)
                if scores[10] > 0:
                    Total_points['large-st'] = scores[10]
                else:
                    result = roll_dice(result, k)  # 세번째 주사위
                    scores = score(result)
                    if scores[10] > 0:
                        Total_points['large-st'] = scores[10]
                    elif scores[9] > 0 and scores[10] == 0:
                        Total_points['small-st'] = scores[9]
    return Total_points, yahtzee


def first_strategy_run(n, result):
    iter_score = np.zeros(n)
    yahtzee_count = np.zeros(n)
    cnt = 0
    for iter in range(0, n):
        yahtzee = 0
        Total_points = {'Ace': -1, 'Twos': -1, 'Threes': -1, 'Fours': -1, 'Fives': -1, 'Sixes': -1,
                        'Three-kinds': -1, 'Four-kinds': -1, 'Full-house': -1, 'small-st': -1, 'large-st': -1,
                        'Yahtzee': -1, 'Chance': -1}
        for episode in range(0, 13):
            result = roll_dice(result, 0)   # First roll 주사위 첫번째
            scores = score(result)  # 1st round
            if scores[11] == 50:  # 야찌일 때,
                yahtzee = yahtzee + 1
                a = int(np.sum(result)/5)
                for i, j in enumerate(Total_points):
                    if i == a-1:
                        if Total_points[j] == -1 and a > 4:
                            Total_points[j] = scores[a-1]
                        elif Total_points['Yahtzee'] == -1:
                            Total_points['Yahtzee'] = 50
                        else:
                            Total_points = max_assign(scores, Total_points, episode)

            elif scores[9] > 0:
                if scores[10] > 0 and Total_points['large-st'] == -1:  # 라지 스트레이트
                    Total_points['large-st'] = scores[10]
                elif Total_points['small-st'] == -1:  # 스몰 스트레이트
                    Total_points, yahtzee = small_straight(scores, result, Total_points, yahtzee, episode)
                else:
                    result = roll_dice(result, 0)  # 두번째 주사위
                    scores = score(result)
                    if Total_points['Ace'] > -1 and Total_points['Twos'] > -1 and Total_points['Threes'] > -1 and \
                            Total_points['Fours'] > -1 and Total_points['Fives'] > -1 and Total_points['Sixes'] > -1 and \
                            Total_points['Three-kinds'] > -1 and Total_points['Four-kinds'] > -1 and Total_points[
                        'Full-house'] > -1:
                        Total_points = max_assign(scores, Total_points, episode)
                    else:
                        Total_points, yahtzee = determine_same_numbers2(scores, result, Total_points, yahtzee,
                                                                        episode)  ##

            elif scores[0] > 1 or scores[1] > 2 or scores[2] > 3 or scores[3] > 4 or scores[4] > 5 or scores[5] > 6:  # determine 조건
                Total_points, yahtzee = determine_same_numbers(scores, result, Total_points, yahtzee, episode)
            
            elif scores[8] > 0 and Total_points['Full-house'] == -1:
                Total_points['Full-house'] = scores[8]

            else:
                result = roll_dice(result, 0)  # 두번째 주사위
                if scores[11] == 50:  # 야찌일 때,
                    yahtzee = yahtzee + 1
                    a = int(np.sum(result) / 5)
                    for i, j in enumerate(Total_points):
                        if i == a - 1:
                            if Total_points[j] == -1 and a > 4:
                                Total_points[j] = scores[a - 1]
                            elif Total_points['Yahtzee'] == -1:
                                Total_points['Yahtzee'] = 50
                            else:
                                Total_points = max_assign(scores, Total_points, episode)
                    """
                    if Total_points['Yahtzee'] == -1:
                        Total_points['Yahtzee'] = 50
                    else:
                        Total_points = max_assign(scores, Total_points, episode)
                    """
                elif scores[8] > 0 and Total_points['Full-house'] == -1:
                    Total_points['Full-house'] = scores[8]
                elif scores[0] > 2 or scores[1] > 4 or scores[2] > 6 or scores[3] > 8 or scores[4] > 10 or scores[5] > 12:  # determine 조건
                    Total_points, yahtzee = determine_same_numbers2(scores, result, Total_points, yahtzee, episode)
                else:
                    Total_points = max_assign(scores, Total_points, episode)

        for i in Total_points:
            if Total_points[i] == -1:
                Total_points[i] = 0
        if Total_points['Ace'] + Total_points['Twos'] + Total_points['Threes'] + Total_points['Fours'] + Total_points['Fives'] + Total_points['Sixes'] > 62:
            iter_score[iter] = iter_score[iter] + 35
        if yahtzee > 1:
            iter_score[iter] = iter_score[iter] + 100 * (yahtzee-1)
        iter_score[iter] = iter_score[iter] + sum(Total_points.values())
        #print('합계 점수는 {}, 야찌는 {}'.format(iter_score[iter], yahtzee))
        #print('Total_score :',Total_points)
        yahtzee_count[iter] = yahtzee
        if Total_points['Chance'] == 0:
            cnt += 1
    return iter_score, yahtzee_count

def second_roll_dice_for_yahtzee(scores, result, Total_points, yahtzee, episode):
    # 1이 2개 이상
    if scores[0] > 1:
        a = []
        for i, j in enumerate(result):
            if j != 1:
                a.append(i)
        result = roll_dice(result, a)  # 세번째 dice
        scores = score(result)
        if scores[11] == 50:
            yahtzee = yahtzee + 1
            if Total_points['Yahtzee'] == -1:
                Total_points['Yahtzee'] = 50
            else:
                Total_points = max_assign(scores, Total_points, episode)
        else:
            Total_points = max_assign(scores, Total_points, episode)

    # 2이 2개 이상
    if scores[1] > 1:
        a = []
        for i, j in enumerate(result):
            if j != 2:
                a.append(i)
        result = roll_dice(result, a)  # 세번째 dice
        scores = score(result)
        if scores[11] == 50:
            yahtzee = yahtzee + 1
            if Total_points['Yahtzee'] == -1:
                Total_points['Yahtzee'] = 50
            else:
                Total_points = max_assign(scores, Total_points, episode)
        else:
            Total_points = max_assign(scores, Total_points, episode)

    # 3이 2개 이상
    if scores[2] > 1:
        a = []
        for i, j in enumerate(result):
            if j != 3:
                a.append(i)
        result = roll_dice(result, a)  # 세번째 dice
        scores = score(result)
        if scores[11] == 50:
            yahtzee = yahtzee + 1
            if Total_points['Yahtzee'] == -1:
                Total_points['Yahtzee'] = 50
            else:
                Total_points = max_assign(scores, Total_points, episode)
        else:
            Total_points = max_assign(scores, Total_points, episode)
    # 4이 2개 이상
    if scores[3] > 1:
        a = []
        for i, j in enumerate(result):
            if j != 4:
                a.append(i)
        result = roll_dice(result, a)  # 세번째 dice
        scores = score(result)
        if scores[11] == 50:
            yahtzee = yahtzee + 1
            if Total_points['Yahtzee'] == -1:
                Total_points['Yahtzee'] = 50
            else:
                Total_points = max_assign(scores, Total_points, episode)
        else:
            Total_points = max_assign(scores, Total_points, episode)

    # 5이 2개 이상
    if scores[4] > 1:
        a = []
        for i, j in enumerate(result):
            if j != 5:
                a.append(i)
        result = roll_dice(result, a)  # 세번째 dice
        scores = score(result)
        if scores[11] == 50:
            yahtzee = yahtzee + 1
            if Total_points['Yahtzee'] == -1:
                Total_points['Yahtzee'] = 50
            else:
                Total_points = max_assign(scores, Total_points, episode)
        else:
            Total_points = max_assign(scores, Total_points, episode)

    # 6이 2개 이상
    if scores[5] > 1:
        a = []
        for i, j in enumerate(result):
            if j != 6:
                a.append(i)
        result = roll_dice(result, a)  # 세번째 dice
        scores = score(result)
        if scores[11] == 50:
            yahtzee = yahtzee + 1
            if Total_points['Yahtzee'] == -1:
                Total_points['Yahtzee'] = 50
            else:
                Total_points = max_assign(scores, Total_points, episode)
        else:
            Total_points = max_assign(scores, Total_points, episode)
    return Total_points, yahtzee

def second_strategy_run(n, result):
    iter_score = np.zeros(n)
    yahtzee_count = np.zeros(n)
    cnt = 0
    for iter in range(0, n):
        yahtzee = 0
        Total_points = {'Ace': -1, 'Twos': -1, 'Threes': -1, 'Fours': -1, 'Fives': -1, 'Sixes': -1,
                        'Three-kinds': -1, 'Four-kinds': -1, 'Full-house': -1, 'small-st': -1, 'large-st': -1,
                        'Yahtzee': -1, 'Chance': -1}

        for episode in range(0, 13):
            result = roll_dice(result, 0)  # First roll 주사위 첫번째
            scores = score(result)  # 1st round
            if scores[11] == 50:  # 야찌일 때,
                yahtzee = yahtzee + 1
                if Total_points['Yahtzee'] == -1:
                    Total_points['Yahtzee'] = 50
                else:
                    Total_points = max_assign(scores, Total_points, episode)

            elif scores[9] > 0:
                if scores[10] > 0 and Total_points['large-st'] == -1:  # 라지 스트레이트
                    Total_points['large-st'] = scores[10]
                elif Total_points['small-st'] == -1:  # 스몰 스트레이트
                    Total_points, yahtzee = small_straight(scores, result, Total_points, yahtzee, episode)
                else:
                    result = roll_dice(result, 0)  # 두번째 주사위
                    scores = score(result)
                    if scores[0] > 1 or scores[1] > 2 or scores[2] > 3 or scores[3] > 4 or scores[4] > 5 or scores[5] > 6:
                        Total_points, yahtzee = second_roll_dice_for_yahtzee(scores, result, Total_points, yahtzee, episode)
                    else:
                        result = roll_dice(result, 0)  # 세번째 주사위
                        scores = score(result)
                        Total_points = max_assign(scores, Total_points, episode)

            elif scores[0] > 1 or scores[1] > 2 or scores[2] > 3 or scores[3] > 4 or scores[4] > 5 or scores[5] > 6:  # determine 조건
                # 1이 2개 이상
                if scores[0] > 1:
                    a = []
                    for i, j in enumerate(result):
                        if j != 1:
                            a.append(i)
                    result = roll_dice(result, a)  # second dice
                    scores = score(result)
                    if scores[11] == 50:
                        yahtzee = yahtzee + 1
                        if Total_points['Yahtzee'] == -1:
                            Total_points['Yahtzee'] = 50
                        else:
                            Total_points = max_assign(scores, Total_points, episode)
                    else:
                        a = []
                        for i, j in enumerate(result):
                            if j != 1:
                                a.append(i)
                        result = roll_dice(result, a)  # third rolling dice
                        scores = score(result)
                        if scores[11] == 50:
                            yahtzee = yahtzee + 1
                            if Total_points['Yahtzee'] == -1:
                                Total_points['Yahtzee'] = 50
                            else:
                                Total_points = max_assign(scores, Total_points, episode)
                        else:
                            Total_points = max_assign(scores, Total_points, episode)
                # 2이 2개 이상
                if scores[1] > 1:
                    a = []
                    for i, j in enumerate(result):
                        if j != 2:
                            a.append(i)
                    result = roll_dice(result, a)  # second dice
                    scores = score(result)
                    if scores[11] == 50:
                        yahtzee = yahtzee + 1
                        if Total_points['Yahtzee'] == -1:
                            Total_points['Yahtzee'] = 50
                        else:
                            Total_points = max_assign(scores, Total_points, episode)
                    else:
                        a = []
                        for i, j in enumerate(result):
                            if j != 2:
                                a.append(i)
                        result = roll_dice(result, a)  # third rolling dice
                        scores = score(result)
                        if scores[11] == 50:
                            yahtzee = yahtzee + 1
                            if Total_points['Yahtzee'] == -1:
                                Total_points['Yahtzee'] = 50
                            else:
                                Total_points = max_assign(scores, Total_points, episode)
                        else:
                            Total_points = max_assign(scores, Total_points, episode)
                # 3이 2개 이상
                if scores[2] > 1:
                    a = []
                    for i, j in enumerate(result):
                        if j != 3:
                            a.append(i)
                    result = roll_dice(result, a)  # second dice
                    scores = score(result)
                    if scores[11] == 50:
                        yahtzee = yahtzee + 1
                        if Total_points['Yahtzee'] == -1:
                            Total_points['Yahtzee'] = 50
                        else:
                            Total_points = max_assign(scores, Total_points, episode)
                    else:
                        a = []
                        for i, j in enumerate(result):
                            if j != 3:
                                a.append(i)
                        result = roll_dice(result, a)  # third rolling dice
                        scores = score(result)
                        if scores[11] == 50:
                            yahtzee = yahtzee + 1
                            if Total_points['Yahtzee'] == -1:
                                Total_points['Yahtzee'] = 50
                            else:
                                Total_points = max_assign(scores, Total_points, episode)
                        else:
                            Total_points = max_assign(scores, Total_points, episode)

                # 4이 2개 이상
                if scores[3] > 1:
                    a = []
                    for i, j in enumerate(result):
                        if j != 4:
                            a.append(i)
                    result = roll_dice(result, a)  # second dice
                    scores = score(result)
                    if scores[11] == 50:
                        yahtzee = yahtzee + 1
                        if Total_points['Yahtzee'] == -1:
                            Total_points['Yahtzee'] = 50
                        else:
                            Total_points = max_assign(scores, Total_points, episode)
                    else:
                        a = []
                        for i, j in enumerate(result):
                            if j != 4:
                                a.append(i)
                        result = roll_dice(result, a)  # third rolling dice
                        scores = score(result)
                        if scores[11] == 50:
                            yahtzee = yahtzee + 1
                            if Total_points['Yahtzee'] == -1:
                                Total_points['Yahtzee'] = 50
                            else:
                                Total_points = max_assign(scores, Total_points, episode)
                        else:
                            Total_points = max_assign(scores, Total_points, episode)

                # 5이 2개 이상
                if scores[4] > 1:
                    a = []
                    for i, j in enumerate(result):
                        if j != 5:
                            a.append(i)
                    result = roll_dice(result, a)  # second dice
                    scores = score(result)
                    if scores[11] == 50:
                        yahtzee = yahtzee + 1
                        if Total_points['Yahtzee'] == -1:
                            Total_points['Yahtzee'] = 50
                        else:
                            Total_points = max_assign(scores, Total_points, episode)
                    else:
                        a = []
                        for i, j in enumerate(result):
                            if j != 5:
                                a.append(i)
                        result = roll_dice(result, a)  # third rolling dice
                        scores = score(result)
                        if scores[11] == 50:
                            yahtzee = yahtzee + 1
                            if Total_points['Yahtzee'] == -1:
                                Total_points['Yahtzee'] = 50
                            else:
                                Total_points = max_assign(scores, Total_points, episode)
                        else:
                            Total_points = max_assign(scores, Total_points, episode)

                # 6이 2개 이상
                if scores[5] > 1:
                    a = []
                    for i, j in enumerate(result):
                        if j != 6:
                            a.append(i)
                    result = roll_dice(result, a)  # second dice
                    scores = score(result)
                    if scores[11] == 50:
                        yahtzee = yahtzee + 1
                        if Total_points['Yahtzee'] == -1:
                            Total_points['Yahtzee'] = 50
                        else:
                            Total_points = max_assign(scores, Total_points, episode)
                    else:
                        a = []
                        for i, j in enumerate(result):
                            if j != 6:
                                a.append(i)
                        result = roll_dice(result, a)  # third rolling dice
                        scores = score(result)
                        if scores[11] == 50:
                            yahtzee = yahtzee + 1
                            if Total_points['Yahtzee'] == -1:
                                Total_points['Yahtzee'] = 50
                            else:
                                Total_points = max_assign(scores, Total_points, episode)
                        else:
                            Total_points = max_assign(scores, Total_points, episode)

            else:  # 1, 2, 3, 5, 6
                if Total_points['small-st'] == -1:
                    result = roll_dice(result, [3, 4])  # 두번째 주사위
                    scores = score(result)
                    if scores[9] > 0:
                        if scores[10] > 0:
                            if Total_points['large-st'] == -1:
                                Total_points['large-st'] = scores[10]
                            else:
                                Total_points['small-st'] = scores[9]
                        else:
                            if Total_points['large-st'] == -1:
                                result = roll_dice(result, [4])  # 세번째 주사위
                                scores = score(result)
                                if scores[10] > 0:
                                    Total_points['large-st'] = scores[10]
                                else:
                                    Total_points['small-st'] = scores[9]
                            else:
                                Total_points['small-st'] = scores[9]
                else:
                    result = roll_dice(result, 0)  # 두번째 주사위
                    scores = score(result)
                    if scores[0] > 1 or scores[1] > 2 or scores[2] > 3 or scores[3] > 4 or scores[4] > 5 or scores[5] > 6:  # determine 조건
                        Total_points, yahtzee = second_roll_dice_for_yahtzee(scores, result, Total_points, yahtzee, episode)

                    else:
                        result = roll_dice(result, 0)  # 세번째 주사위
                        scores = score(result)
                        Total_points = max_assign(scores, Total_points, episode)
        for i in Total_points:
            if Total_points[i] == -1:
                Total_points[i] = 0
        iter_score[iter] = iter_score[iter] + sum(Total_points.values())
        #print('Yahtzee 전략 합계 점수는 {}, 야찌는 {}'.format(iter_score[iter], yahtzee))
        #print('Yahtzee 전략 Total_score :', Total_points)
        yahtzee_count[iter] = yahtzee
        if Total_points['Chance'] == 0:
            cnt += 1
    return iter_score, yahtzee_count

result = [0, 0, 0, 0, 0]

n=10000
x = np.arange(0,n)
points1, yahtzee1 = random_strategy_run(n, result)
points2, yahtzee2 = first_strategy_run(n, result)
points3, yahtzee3 = second_strategy_run(n, result)

points1_mean = np.mean(points1)
points1_std = np.std(points1)
points2_mean = np.mean(points2)
points2_std = np.std(points2)
points3_mean = np.mean(points3)
points3_std = np.std(points3)

plt.figure(0)
plt.plot(x,points1, label='random', color='red')
plt.plot(x,points2, label='Upper-bonus', color='blue')
plt.plot(x,points3, label='Yahtzee', color='green')
plt.xlabel('number of games')
plt.ylabel('Total points')
plt.title('Total points of Each strategy')
plt.grid()
plt.legend()
plt.tight_layout()
plt.savefig('total_points_of_3strategy.png')
plt.show()

plt.figure(1)
plt.plot(points1)
#plt.fill_between(x,points1-points1_std,points1+points1_std, alpha=0.3, edgecolor='red', facecolor='red', linewidth=0, antialiased='True')
plt.axhline(np.mean(points1), 0, n-1, color='lightgray', linestyle='--', linewidth=2)
plt.text(int(0.2*n), np.mean(points1), 'average point: {}'.format(np.mean(points1)), fontsize = 12, color='black', horizontalalignment='center', verticalalignment='bottom')
plt.xlabel('number of games')
plt.ylabel('Total points')
plt.title('Total points of random strategy')
plt.grid()
plt.tight_layout()
plt.savefig('total_points_of_random_strategy.png')
plt.show()

plt.figure(2)
plt.plot(points2)
#plt.fill_between(x,points1-points1_std,points1+points1_std, alpha=0.3, edgecolor='red', facecolor='red', linewidth=0, antialiased='True')
plt.axhline(np.mean(points2), 0, n-1, color='lightgray', linestyle='--', linewidth=2)
plt.text(int(0.2*n), np.mean(points2), 'average point: {}'.format(np.mean(points2)), fontsize = 12, color='black', horizontalalignment='center', verticalalignment='bottom')
plt.xlabel('number of games')
plt.ylabel('Total points')
plt.title('Total points of Upper-bonus strategy')
plt.grid()
plt.tight_layout()
plt.savefig('total_points_of_upper-bonus_strategy.png')
plt.show()

plt.figure(3)
plt.plot(points3)
#plt.fill_between(x,points1-points1_std,points1+points1_std, alpha=0.3, edgecolor='red', facecolor='red', linewidth=0, antialiased='True')
plt.axhline(np.mean(points3), 0, n-1, color='lightgray', linestyle='--', linewidth=2)
plt.text(int(0.2*n), np.mean(points3), 'average point: {}'.format(np.mean(points3)), fontsize = 12, color='black', horizontalalignment='center', verticalalignment='bottom')
plt.xlabel('number of games')
plt.ylabel('Total points')
plt.title('Total points of Yahtzee strategy')
plt.grid()
plt.tight_layout()
plt.savefig('total_points_of_yahtzee_strategy.png')
plt.show()

k=int(n/100)
p1 = np.zeros(int(n/100))
p2 = np.zeros(int(n/100))
p3 = np.zeros(int(n/100))
for i in range(0, n):
    for j in range(0, int(n/100)):
        p1[j]=np.mean(points1[0*j:k*(j+1)])
        p2[j] = np.mean(points2[0 * j:k * (j + 1)])
        p3[j] = np.mean(points3[0 * j:k * (j + 1)])
x1=np.arange(0,int(n/100))
p1_std=np.std(p1)
p2_std=np.std(p2)
p3_std=np.std(p3)

plt.figure(4)
plt.plot(x1,p1, label='random', color='red')
plt.fill_between(x1,p1-2*p1_std,p1+2*p1_std, alpha=0.3, edgecolor='red', facecolor='red', linewidth=0, antialiased='True')

plt.plot(x1,p2, label='Upper-bonus', color='blue')
plt.fill_between(x1,p2-2*p2_std,p2+2*p2_std, alpha=0.3, edgecolor='blue', facecolor='blue', linewidth=0, antialiased='True')

plt.plot(x1,p3, label='Yahtzee', color='green')
plt.fill_between(x1,p3-2*p3_std,p3+2*p3_std, alpha=0.3, edgecolor='green', facecolor='green', linewidth=0, antialiased='True')

plt.xlabel('number of games')
plt.ylabel('Total average points')
plt.title('Total points of Each strategy')
plt.grid()
plt.legend()
plt.tight_layout()
#plt.show()
plt.savefig('Average_total_points_of_3_strategy.png')

plt.figure(5)
plt.xlabel('Total points')
plt.ylabel('Frequency')
plt.title('Histogram of Random strategy')
plt.hist(points1, bins=100)
plt.axvline(np.mean(points1), 0, 1, color='lightgray', linestyle='--', linewidth=2)
plt.text(np.mean(points1)-40, np.mean(points1), 'average point: {}'.format(np.mean(points1)), fontsize = 12, color='black', horizontalalignment='center', verticalalignment='bottom')
plt.tight_layout()
plt.grid()
#plt.show()
plt.savefig('Histogram_of_random_strategy.png')

plt.figure(6)
plt.xlabel('Total points')
plt.ylabel('Frequency')
plt.title('Histogram of Upper-bonus strategy')
plt.hist(points2, bins=100)
plt.axvline(np.mean(points2), 0, 1, color='lightgray', linestyle='--', linewidth=2)
plt.text(np.mean(points2)-40, np.mean(points2), 'average point: {}'.format(np.mean(points2)), fontsize = 12, color='black', horizontalalignment='center', verticalalignment='bottom')
plt.tight_layout()
plt.grid()
#plt.show()
plt.savefig('Histogram_of_upper-bonus_strategy.png')

plt.figure(7)
plt.xlabel('Total points')
plt.ylabel('Frequency')
plt.title('Histogram of Yahtzee strategy')
plt.hist(points3, bins=100)
plt.axvline(np.mean(points3), 0, 1, color='lightgray', linestyle='--', linewidth=2)
plt.text(np.mean(points3)-40, np.mean(points3), 'average point: {}'.format(np.mean(points3)), fontsize = 12, color='black', horizontalalignment='center', verticalalignment='bottom')
plt.tight_layout()
plt.grid()
#plt.show()
plt.savefig('Histogram_of_yahtzee_strategy.png')

print('random mean:', np.mean(points1))
print('best mean:', np.mean(points2))
print('yahtzee mean:', np.mean(points3))

print('random std:', np.std(points1))
print('best std:', np.std(points2))
print('yahtzee std:', np.std(points3))

print('# of yahtzee / random :', np.mean(yahtzee1))
print('# of yahtzee / best :', np.mean(yahtzee2))
print('# of yahtzee / yahtzee :', np.mean(yahtzee3))