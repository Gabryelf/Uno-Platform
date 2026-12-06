from sqlalchemy import Column, Integer, String, JSON, DateTime, Enum
from sqlalchemy.sql import func
from typing import Optional
from enum import Enum as SqlEnum
from db import Base


class GameState(SqlEnum):
    WAITING = "waiting"
    PLAYING = "playing"
    FINISHED = "finished"


class Game(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True)
    type = Column(String, nullable=False, default="tic_tac_toe")
    state = Column(Enum(GameState), default=GameState.WAITING)
    board = Column(JSON, nullable=False)  # list[list[str]]
    winner = Column(String, nullable=True)
    current_player_id = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

