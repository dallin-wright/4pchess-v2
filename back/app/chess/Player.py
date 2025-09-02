class Player:
    player_id: int
    name: str
    color: str
    startingLocation: str

    def __init__(self, player_id, name, color, startingLocation):
        self.player_id = player_id
        self.name = name
        self.color = color
        self.startingLocation = startingLocation