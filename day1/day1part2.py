"""

"""
from collections import Counter
from functools import *
from operator import *
def func():
    with open('input1.txt') as f: 
        lines = f.read().strip().splitlines()
    wumbo = Counter(lines)
    lst = list(wumbo.items())
    lst.sort(key = lambda x: -x[1])
    lst = [int(x) for x,_ in lst[-3:]]
    return reduce(mul,lst)
print(func())
