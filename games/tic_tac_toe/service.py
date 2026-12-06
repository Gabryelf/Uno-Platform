from typing import List, Optional
from services.game_engine import check_win, check_draw


def apply_move(board: List[List[Optional[str]]], row: int, col: int, symbol: str) -> List[List[Optional[str]]]:
    """
    Студент реализует валидацию хода и применение хода.
    """
    n = len(board)
    if not (0 <= row < n and 0 <= col < n):
        raise ValueError("Invalid coordinates")
    if board[row][col] is not None:
        raise ValueError("Cell already occupied")

    board[row][col] = symbol
    return board


def get_game_result(board: List[List[Optional[str]]]) -> dict:
    """
    Студент использует готовые примитивы для определения результата.
    Возвращает: {"status": "playing"|"finished", "winner": str|None}
    """
    winner = check_win(board)
    if winner:
        return {"status": "finished", "winner": winner}
    if check_draw(board):
        return {"status": "finished", "winner": None}
    return {"status": "playing"}
