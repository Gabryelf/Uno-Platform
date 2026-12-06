from pydantic import BaseModel
from typing import List, Optional


class MoveRequest(BaseModel):
    game_id: int
    player_id: int
    row: int
    col: int


class GameResponse(BaseModel):
    id: int
    type: str
    state: str
    board: List[List[Optional[str]]]
    winner: Optional[str]
    message: Optional[str]

