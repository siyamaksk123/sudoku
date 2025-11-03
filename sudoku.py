def find_empty(a):
    for i in range(9):
        for j in range(9):
            if a[i][j] == 0:
                return i, j
    return -1, -1

def is_valid(a, i, j, x):

    for m in range(9):
        if a[i][m] == x:
            return False
    
    for n in range(9):
        if a[n][j] == x:
            return False
    
    box_i = (i // 3) * 3
    box_j = (j // 3) * 3
    for w in range(3):
        for v in range(3):
            if a[box_i + w][box_j + v] == x:
                return False
    
    return True

def solution(a):
    i, j = find_empty(a)
    if i == -1 and j == -1:
        return True 
    
    for x in range(1, 10):
        if is_valid(a, i, j, x):
            a[i][j] = x
            
            if solution(a):
                return True
            
            a[i][j] = 0
    
    return False

sudoku_medium = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]


def print_sudoku(a):
    for c in a:
        print(c)
print('test')
print_sudoku(sudoku_medium)
print('solution')
if solution(sudoku_medium):
    print_sudoku(sudoku_medium)
else:
    print('قابل حل نیست')