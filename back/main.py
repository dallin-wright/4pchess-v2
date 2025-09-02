from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse

from app.chess.ChessBoard import ChessBoard
from app.chess.Player import Player

app = FastAPI()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        
        if data == "get_board":
            chess_board = ChessBoard()
            await websocket.send_text(f"Current board state: {chess_board.board}")
        else:
            await websocket.send_text(f"Message text was: {data}")
        
@app.get("/board")
async def get_board():
    chess_board = ChessBoard()
    chess_board.addPlayer(Player(1, "Alice", "White", "left"))
    return {"board": chess_board.board}
