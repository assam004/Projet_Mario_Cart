from model.road_tile import RoadTile
from constants import TILE_SIZE
from model.terrain import Terrain, Road, Grass, Dirt, Ice, Void
from model.block import Block

class Circuit:

    def __init__(self,  grid: list[list[RoadTile]]):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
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
        """place un bloc sur une case du circuit"""
        tile = self.get_tile(col,row)

        if tile is not None:
            tile.block = block
            tile.sprite = None

    def get_block_at_pixel(self, px: float, py: float) -> Block | None:
        """Renvoie le bloc situe aux coordonnees donnees."""

        tile = self.get_tile_at_pixel(px, py)
        if tile is not None:
            return tile.block
        return None