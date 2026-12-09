
def min_instruction(code):
    l = 1
    n = len(code)
    found = False
    
    while l <= n and not found:
        found = True
        groups = {}
        for i in range(n):
            idx = i % l
            els = groups.get(idx, set())
            els.add(code[i])
            groups[idx] = els 
        
        for idx in groups:
            els = groups[idx]
            els.discard("?")
            if len(els) > 1:
                found = False
                l += 1
                break
    return l

f = open("4/input.txt")
code = "".join(f.read().splitlines())
    
print(min_instruction(code))
