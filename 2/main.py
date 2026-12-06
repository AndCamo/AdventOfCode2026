steps = "roygbv"
from collections import Counter

def find_distance(program: str):
    robot_pos = 0
    distance = 0
    for waypoint in program:
        target = steps.index(waypoint)
        if target > robot_pos:
            distance += target - robot_pos
        else:
            distance += ((6 - robot_pos) + target)
        
        robot_pos = target
    return distance

def find_max_distance(program: str):
    counter = Counter(program)
    robot_pos = 0
    total_dist = 0
    
    while list(counter.keys()):
        # find the furthest waypoint 
        target = None
        next_step = 0
        for i in range(len(steps)):
            target = steps[robot_pos - i % 6]
            if counter.get(target, None):
                break
        
        
        dist = ((steps.index(target) - robot_pos - 1) % 6) + 1
        total_dist += dist
        
        counter[target] -= 1
        if counter[target] == 0:
            del counter[target]
        
        robot_pos = steps.index(target)
    
    return total_dist
        
        
    
        
        

with open("2/input.txt") as f:
  path = f.read()
  print(find_max_distance(path))
  

