import re

def list_combinations(buttons: list):
    combinations = set()
    
    for x in buttons:
        combinations.add((x))
        for y in buttons:
            combinations.add((x,y))
            for z in buttons:
                combinations.add((x, y, z))
                
    return combinations

def exec_button(input, operation):
    # Append [A]
    if re.fullmatch(r"\[\d\]", operation):
        if input == 0:
            return int(operation[1])
        else:
            return input*10 + int(operation[1])
    # Multiply [*A]
    if re.fullmatch(r"\[\*\d\]", operation):
        return input * int(operation[2])
    # Divide [/A]
    if re.fullmatch(r"\[\/\d\]", operation):
        return int(input / int(operation[2]))
    
    # Substitute [A->B]
    if re.fullmatch(r"\[\d->\d\]", operation):
        return int(str(input).replace(operation[1], operation[4]))
    
    # octal conversion [oct]
    if re.fullmatch(r"\[oct\]", operation):
        oct = 0
        i = 0
        while input > 0:
            oct = oct + ((input % 8) * 10**i) 
            i += 1
            input = input // 8
        return oct    
    
    if re.fullmatch(r"\[bksp\]", operation):
        return input // 10
        
        

buttons = open("5/input.txt").read().split()

results = {0}    
active = {0}     

while active:
    new = set() 
    for value in active:
        for button in buttons:
            tmp = exec_button(value, button)
            if tmp < 10000 and tmp not in results:
                new.add(tmp)

    results.update(new) 
    active = new         

print(sum(results))
        