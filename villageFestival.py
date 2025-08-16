'''

Question: Village Festival Coconut Problem
In a small village, there are 100 families.
Every year during the grand festival, each family prays to God and breaks 1 coconut in front of
the temple.
But here’s the twist:
● Not all coconuts are of the perfect round shape (which is considered sacred).
● Some coconuts are oval, cracked, or irregular and are not counted as perfect
offerings.
A survey is conducted to record the shape of each family’s coconut.
�
�
 You are given an array of size 100, where each element represents the coconut shape
offered by a family:
● "R" → Round (perfect shape)
● "O" → Oval (not perfect)
● "C" → Cracked (not perfect)
● "I" → Irregular (not perfect)
Tasks:
1. Count the total number of families who offered a perfect round coconut ("R").
2. Find the percentage of families who offered perfect coconuts.
3. Check if all families prayed sincerely (i.e., each family broke at least one coconut).
○ If yes, print
✅
 "All families participated"
○ If not, print
❌
 "Some families did not participate"

4. Bonus: Find the longest continuous streak of families who offered perfect round
coconuts (like consecutive "R" values in the array).

Example Input:
coconuts = ["R", "O", "R", "R", "C", "I", "R", "R", "R", "O", ... up
to 100]

Example Output:
Total perfect coconuts: 47
Percentage of perfect coconuts: 47%
All families participated
✅

Longest streak of perfect coconuts: 5

'''

import random

coconuts=['R', 'O', 'C', 'I']
list1=[random.choice(coconuts) for i in range(100)]
print(len(list1))

def function(list1):
    # ● "R" → Round(perfect
    # shape)
    # ● "O" → Oval(not perfect)
    # ● "C" → Cracked(not perfect)
    # ● "I" → Irregular(not perfect)

    '''  1. Count the total number of families who offered a perfect round coconut ("R").'''
    toatl_perfect_round=list1.count('R')

    '''2. Find the percentage of families who offered perfect coconuts. '''
    ''' per=obtained/total * 100'''
    percentage=int((toatl_perfect_round/len(list1))*100 )

    # 3. Check if all families prayed sincerely (i.e., each family broke at least one coconut).
    if len(list1)==100:
        msg="All families participated"
    else:
        msg="Some families did not participate"

    print(f"Total perfect coconuts: {toatl_perfect_round}")
    print(f"Percentage of perfect coconuts: {percentage}%")
    print(msg)

print(function(list1))