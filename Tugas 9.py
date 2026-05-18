# ================= MENU PROGRAM REKURSIF =================

# ---------- 1. N QUEENS ----------
def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or \
           board[i] - i == col - row or \
           board[i] + i == col + row:
            return False
    return True

def solve_n_queens(n, row=0, board=[]):
    if row == n:
        return [board[:]]
    
    solutions = []
    for col in range(n):
        if is_safe(board, row, col):
            board.append(col)
            solutions += solve_n_queens(n, row + 1, board)
            board.pop()
    return solutions

def run_nqueens():
    n = int(input("Ukuran papan: "))
    solutions = solve_n_queens(n)
    if solutions:
        print("Solusi:")
        for sol in solutions[0]:
            print(" ".join("Q" if i == sol else "." for i in range(n)))
    else:
        print("Tidak ada solusi")


# ---------- 2. KNIGHT TOUR ----------
N = 8
moves = [(2,1),(1,2),(-1,2),(-2,1),(-2,-1),(-1,-2),(1,-2),(2,-1)]

def is_valid(x, y, board):
    return 0 <= x < N and 0 <= y < N and board[x][y] == -1

def solve_knight(board, x, y, move_i):
    if move_i == N*N:
        return True
    
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if is_valid(nx, ny, board):
            board[nx][ny] = move_i
            if solve_knight(board, nx, ny, move_i+1):
                return True
            board[nx][ny] = -1
    return False

def run_knight():
    board = [[-1]*N for _ in range(N)]
    x = int(input("Posisi awal X (0-7): "))
    y = int(input("Posisi awal Y (0-7): "))
    
    board[x][y] = 0
    
    if solve_knight(board, x, y, 1):
        for row in board:
            print(row)
    else:
        print("Tidak ada solusi")


# ---------- 3. KNAPSACK ----------
def knapsack(weights, target, index=0, current=[]):
    if target == 0:
        return current
    if target < 0 or index >= len(weights):
        return None
    
    ambil = knapsack(weights, target - weights[index], index+1, current + [weights[index]])
    if ambil:
        return ambil
    
    return knapsack(weights, target, index+1, current)

def run_knapsack():
    weights = [2,5,6,9,12,14,20]
    target = int(input("Target berat: "))
    
    result = knapsack(weights, target)
    if result:
        print("Kombinasi:", result)
    else:
        print("Tidak ada solusi")


# ================= MENU =================
while True:
    print("\n=== MENU ===")
    print("1. N-Queens")
    print("2. Knight Tour")
    print("3. Knapsack")
    print("0. Keluar")
    
    pilih = input("Pilih menu: ")
    
    if pilih == "1":
        run_nqueens()
    elif pilih == "2":
        run_knight()
    elif pilih == "3":
        run_knapsack()
    elif pilih == "0":
        break
    else:
        print("Pilihan tidak valid")