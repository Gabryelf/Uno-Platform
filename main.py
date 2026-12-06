from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional

from config import Config
from db import engine, get_db, SessionLocal
from models import Base, Game, GameState
from schemas import MoveRequest, GameResponse
from games.tic_tac_toe.service import apply_move, get_game_result

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Math Games Platform")


@app.post("/games", response_model=GameResponse)
def create_game(db: Session = Depends(get_db)):
    n = 3
    board = [[None for _ in range(n)] for _ in range(n)]
    game = Game(type="tic_tac_toe", state=GameState.PLAYING, board=board, current_player_id=1)
    db.add(game)
    db.commit()
    db.refresh(game)
    return GameResponse(
        id=game.id,
        type=game.type,
        state=game.state.value,
        board=game.board,
        winner=game.winner,
        message="Game created"
    )


@app.post("/games/{game_id}/move", response_model=GameResponse)
def make_move(game_id: int, request: MoveRequest, db: Session = Depends(get_db)):
    game: Optional[Game] = db.query(Game).filter(Game.id == game_id).first()
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    if game.state == GameState.FINISHED:
        raise HTTPException(status_code=400, detail="Game already finished")

    symbol = "X" if request.player_id % 2 == 1 else "O"

    try:
        updated_board = apply_move(game.board, request.row, request.col, symbol)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    result = get_game_result(updated_board)

    game.board = updated_board
    game.state = GameState.FINISHED if result["status"] == "finished" else GameState.PLAYING
    game.winner = result["winner"]
    db.commit()
    db.refresh(game)

    return GameResponse(
        id=game.id,
        type=game.type,
        state=game.state.value,
        board=game.board,
        winner=game.winner,
        message=f"Move applied by player {request.player_id}"
    )

