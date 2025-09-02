from app.chess.Player import Player


class ChessBoard:
    board: list[list[str]]
    playerStartLocations: set[str]
    
    def __init__(self):
        self.playerStartLocations = set()
        self.initializeBoard()
        
        
    def initializeBoard(self):
        self.board = [["" for _ in range(14)] for _ in range(14)]
        
        def mark_block_X(r_start, c_start):
            for i in range(r_start, r_start + 3):
                for j in range(c_start, c_start + 3):
                    self.board[i][j] = "X"

        n = len(self.board)
        # mark the four 3 x 3 corners as blocked (unplayable squares)
        mark_block_X(0, 0)          # top-left
        mark_block_X(0, n - 3)      # top-right
        mark_block_X(n - 3, 0)      # bottom-left
        mark_block_X(n - 3, n - 3)  # bottom-right
        
        
    def addPlayer(self, player: Player):
        # check if the starting location is already occupied
        if player.startingLocation in self.playerStartLocations:
            raise ValueError(f"Starting location {player.startingLocation} is already occupied.")
        
        self.playerStartLocations.add(player.startingLocation)
        
        n = len(self.board)  # board size
        start_coords = []

        blocked = 3  # blocked corner size
        gap = n - 2 * blocked  # size of free space between corners (8 in a 14x14 board)

        if player.startingLocation == "top":
            # top row, between top-left and top-right corners
            start_coords = [(0, c) for c in range(blocked, n - blocked)] + [(1, c) for c in range(blocked, n - blocked)]
        elif player.startingLocation == "bottom":
            # bottom row, between bottom-left and bottom-right corners
            start_coords = [(n-2, c) for c in range(blocked, n - blocked)] + [(n-1, c) for c in range(blocked, n - blocked)]
        elif player.startingLocation == "left":
            # left column, between top-left and bottom-left corners
            start_coords = [(r, 0) for r in range(blocked, n - blocked)] + [(r, 1) for r in range(blocked, n - blocked)]
        elif player.startingLocation == "right":
            # right column, between top-right and bottom-right corners
            start_coords = [(r, n-2) for r in range(blocked, n - blocked)] + [(r, n-1) for r in range(blocked, n - blocked)]
        else:
            raise ValueError(f"Invalid starting location {player.startingLocation}.")

        # Place player pieces
        for r, c in start_coords:
            if self.board[r][c] == "":
                print(f"Placing {player.color[0].upper()} at ({r}, {c})")
                self.board[r][c] = player.color[0].upper()


