from collections import Counter
from functools import *
from operator import *
def func():
    with open('input.txt') as f: 
        lines = f.read().strip()
    pos = 0
    dist = 0
    pattern = 'roygbv'
    for color in lines:
        nxt = pattern.index(color)
        travel = (nxt - pos) % 6 
        dist += travel if travel else 6
    print(dist)





func()
        
        


    