class Block:
    """Represente un bloc placé sur une case du circuit."""

    def __init__(self, name: str, color: tuple):
        self.name = name
        self.color = color


class BoostBlock(Block):
    """Représente un bloc d'accélération."""

    def __init__(self):
        Block.__init__(self, "boost", (255, 165, 0))


class CheckpointBlock(Block):
    """Représente un point de passage du circuit."""

    def __init__(self, number: int):
        Block.__init__(self, "checkpoint", (255, 255, 0))
        self.number = number


class FinishBlock(Block):
    """Représente la ligne d'arrivée."""

    def __init__(self):
        Block.__init__(self, "finish", (255, 255, 255))


class MotorBlock(Block):
    """Bloc qui désactive le moteur."""

    def __init__(self):
        Block.__init__(self, "motor", (229, 115, 115))


class FreinBlock(Block):
    """Bloc qui désactive le freinage."""

    def __init__(self):
        Block.__init__(self, "frein", (149, 117, 205))


class DirectionBlock(Block):
    """Bloc qui désactive la direction."""

    def __init__(self):
        Block.__init__(self, "direction", (100, 181, 246))


class ResetBlock(Block):
    """Bloc qui réactive les commandes."""

    def __init__(self):
        Block.__init__(self, "reset", (0, 255, 0))