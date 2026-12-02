from collections import Counter
from functools import *
from operator import *
from itertools import *
from math import *
def func():
    with open('input.txt') as f: 
        lines = f.read().strip()
    pos = 0
    dist = 0
    pattern = 'roygbv'
    cnt = Counter(lines)
    for i in range(len(lines)): 
        for j in range(6): 
            nxt = (pos-j)%6
            if cnt[pattern[nxt]]:
                break
        cnt[pattern[nxt]]-=1
        travel = nxt-pos
        dist += travel % 6 or 6
        pos = nxt
    print(dist)
func()

        


    