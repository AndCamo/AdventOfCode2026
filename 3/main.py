def solve_problem_1(grid):
    size = len(grid)
    counter = 0
    for i in range(size):
        for j in range(size):
            if grid[i][j] == '.':
                continue
            else:
                # print(f"Trovato vertice in {i, j}")            
                # find opposite point
                for k in range(1, size - max(i, j)):
                    if grid[i + k][j + k] == '#':
                        # print(f"Trovato vertice opposto in {i+k, j+k}")            
                        if grid[i + k][j] == '#' and grid[i][j + k] == '#':
                            counter += 1
    return counter


def solve_problem_2(grid):
    points = {
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == "#"
    }
    
    counter = 0 
    for a in points:
        for b in points:
            if a == b:
                continue
            dr = b[0] - a[0]
            dc = b[1] - a[1]
            
            c = (b[0] + dc, b[1] - dr)
            d = (a[0] + dc, a[1] - dr)
            
            if c in points and d in points:
                counter += 1
    
    return counter // 4
            

with open("3/input.txt") as f:
  grid = f.read().splitlines()


print(solve_problem_2(grid))