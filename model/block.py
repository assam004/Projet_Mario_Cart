class Block:
    """Represente un bloc placé sur une case du circuit."""

    def __init__(self, name: str, color: tuple):
        self.name = name
        self.color = color


class BoostBlock(Block):
    """Représente un bloc d'accélération."""

    def __init__(self, direction):
        Block.__init__(self, "boost", (255, 165, 0))
        self.direction = direction


class CheckpointBlock(Block):
    """Représente un point de passage du circuit."""

    def __init__(self, number: int):
        Block.__init__(self, "checkpoint", (255, 255, 0))
        #num du checkpoint pour respecter l'ordre de passage
        self.number = number


class FinishBlock(Block):
    """Représente la ligne d'arrivée."""

    def __init__(self):
        Block.__init__(self, "finish", (255, 255, 255))

class StartBlock(Block):
    """Représente la position de depart d'un joueur."""

    def __init__(self, number: int):
        Block.__init__(self, "start", (180, 180, 180))
        #num du joueur associé au bloc de départ
        self.number = number
