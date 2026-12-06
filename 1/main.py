import math

def get_counters(input: list):
    counter = {}
    maxs = {}

    for el in input:
        c = counter.get(el, 0)
        c = c + 1
        
        counter[el] = c
        
        tmp = maxs.get(c, [])
        tmp.append(el)
        maxs[c] = tmp
    
    return maxs

def solve_part_1(input: list):
    counters = get_counters(input)     
    keys = list(counters.keys())
    for x in reversed(keys):
        if len(counters[x]) >= 3:
            return math.prod(counters[x])

def solve_part_2(input: list):
    counters = get_counters(input)     
    
    leasts = []
    i = 1
    while len(leasts) < 3:
        tmp = set(counters[i]) - set(counters[i+1]) 
        i += 1
        leasts += tmp

    return math.prod(leasts)


with open("1/input.txt") as f:
  ids = [int(x) for x in f.read().splitlines()]

print(f"Problem 1 solution: {solve_part_1(ids)}")
print(f"Problem 2 solution: {solve_part_2(ids)}")



    
    
    
        




    