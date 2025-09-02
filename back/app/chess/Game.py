from app.chess.ChessBoard import ChessBoard


class Game:
    game_id: int
    players: list
    board: ChessBoard

    def __init__(self, game_id, players):
        self.game_id = game_id
        self.players = players
        
    def start_game(self):
        self.board = ChessBoard()