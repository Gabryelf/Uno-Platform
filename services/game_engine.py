from typing import List, Optional, Tuple


def check_win(board: List[List[Optional[str]]]) -> Optional[str]:
    n = len(board)
    # строки
    for r in range(n):
        if all(board[r][c] == board[r][0] and board[r][c] is not None for c in range(n)):
            return board[r][0]
    # столбцы
    for c in range(n):
        if all(board[r][c] == board[0][c] and board[r][c] is not None for r in range(n)):
            return board[0][c]
    # диагонали
    if all(board[i][i] == board[0][0] and board[i][i] is not None for i in range(n)):
        return board[0][0]
    if all(board[i][n - 1 - i] == board[0][n - 1] and board[i][n - 1 - i] is not None for i in range(n)):
        return board[0][n - 1]
    return None

def check_draw(board: List[List[Optional[str]]]) -> bool:
    return all(cell is not None for row in board for cell in row)
