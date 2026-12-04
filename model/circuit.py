
from model.road_tile import RoadTile
from constants import TILE_SIZE
from model.terrain import Terrain, Road, Grass, Dirt, Ice, Void
from model.block import Block, BoostBlock, CheckpointBlock, FinishBlock, StartBlock


class Circuit:
    """Circuit composé d'une grille de cases."""

    def __init__(self, grid: list[list[RoadTile]]):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """Renvoie une case du circuit."""

        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """Renvoie la case située aux coordonnées en pixels."""

        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)

        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """Renvoie la largeur du circuit en pixels."""
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Renvoie la hauteur du circuit en pixels."""
        return self.rows * TILE_SIZE

    def get_terrain_at_pixel(self, px: float, py: float) -> Terrain | None:
        """Renvoie le terrain situé aux coordonnées données."""

        tile = self.get_tile_at_pixel(px, py)

        if tile is not None:
            return tile.terrain

        return None

    @staticmethod
    def from_layout(layout: list[str]) -> "Circuit":
        """Crée un circuit à partir d'une grille de caractères."""

        terrains = {
            "R": Road,
            "G": Grass,
            "D": Dirt,
            "I": Ice,
            "V": Void
        }

        grid = []

        for row_idx in range(len(layout)):
            row = []

            for col_idx in range(len(layout[row_idx])):
                letter = layout[row_idx][col_idx]
                terrain = terrains[letter]()
                tile = RoadTile(col_idx, row_idx, terrain)
                row.append(tile)

            grid.append(row)

        return Circuit(grid)

    def set_block(self, col: int, row: int, block: Block) -> None:
        """Place un bloc sur une case du circuit."""

        tile = self.get_tile(col, row)

        if tile is not None:
            tile.block = block
            tile.sprite = None

    def get_block_at_pixel(self, px: float, py: float) -> Block | None:
        """Renvoie le bloc situé aux coordonnées données."""

        tile = self.get_tile_at_pixel(px, py)

        if tile is not None:
            return tile.block

        return None


def create_circuit(circuit_id):
    """Crée le circuit choisi avec ses terrains et ses blocs."""

    # CIRCUIT 1
    if circuit_id == 1:
        layout = [
            "VVVVVVVVVVVVVVVV",
            "VVVVVVVVVVVVVVVV",
            "VIIRRRRRRRRRRRRV",
            "VIIRRRRRRRRRRRRV",
            "VRRGGGGGGGGGGRRV",
            "VRRGGGGGGGGGGRRV",
            "VRRGGGGGGGGGGRRV",
            "VRRGGGGGGGGGGRRV",
            "VRRRRRRRRRRRRIIV",
            "VRRRRRRRRRRRRIIV",
            "VVVVVVVVVVVVVVVV",
            "VVVVVVVVVVVVVVVV"
        ]

    # CIRCUIT 2
    elif circuit_id == 2:
        layout = [
            "VVVVVVVVVVVVVVVV",
            "VGGGGGGGGGGGGGGV",
            "VIIRRRRRRRRRRRRV",
            "VIIRRRRRRRRRRRRV",
            "VRRGGGGGGGGGGRRV",
            "VRRGRRDRRRGGGIRV",
            "VIIGRRDRRRGGGRIV",
            "VIIGRIVVRRVGVRRV",
            "VRRRRRVVRRRRRIIV",
            "VRRRRRVVRRRRRIRV",
            "VVVVVVVVVVVVVVVV",
            "VVVVVVVVVVVVVVVV"
]

    else:
        raise ValueError("Circuit inconnu")

    # Création de la grille
    circuit = Circuit.from_layout(layout)

    if circuit_id == 1:

        # BLOCS DU CIRCUIT 1
        for col in range(1, 3):
            circuit.set_block(col, 6, CheckpointBlock(1))

        # Checkpoint 2
        for row in range(8, 10):
            circuit.set_block(7, row, CheckpointBlock(2))

        # Boosts en haut
        for row in range(2, 4):
            circuit.set_block(11, row, BoostBlock())

        # Boosts en bas
        for row in range(8, 10):
            circuit.set_block(4, row, BoostBlock())

          # BLOCS DU CIRCUIT 2
    elif circuit_id == 2:

        # Checkpoint 1 : anciennes positions des x à gauche
        for row in range(8, 10):
            circuit.set_block(3, row, CheckpointBlock(1))

        # Checkpoint 2 : anciennes positions des x à droite
        for row in range(8, 10):
            circuit.set_block(11, row, CheckpointBlock(2))

        # Boosts
        for row in range(2, 4):
          circuit.set_block(11, row, BoostBlock())

    # BLOCS COMMUNS AUX DEUX CIRCUITS

    # Ligne d'arrivée
    for row in range(2, 4):
        circuit.set_block(7, row, FinishBlock())

    # Départs des joueurs
    circuit.set_block(8, 2, StartBlock(1))
    circuit.set_block(8, 3, StartBlock(2))

    return circuit
