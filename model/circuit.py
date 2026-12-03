from model.road_tile import RoadTile
from constants import TILE_SIZE
from model.terrain import Terrain, Road, Grass, Dirt, Ice, Void
from model.block import Block

class Circuit:
    """circuit composé d'une grille de cases."""
    def __init__(self,  grid: list[list[RoadTile]]):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """renvoie une case du circuit selon la ligne et col"""

        #verifie que les coordonnées sont dans le circuit
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """renvoie la case situer aux corronnées en pixels"""

        #converti les pixels en indice de la grille
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """renvoie la largeur du circuit en pixels"""
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """renvoie la hauteur du circuit en pixels"""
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

        #on associe chaque caractere a un type de terrain
        terrains = {
            "R": Road,
            "G": Grass,
            "D": Dirt,
            "I": Ice,
            "V": Void
        }

        grid = []
        #parcourt les ligne du circuit
        for row_idx in range(len(layout)):
            row = []
            #creer chaque case avec le terrain correspondant
            for col_idx in range(len(layout[row_idx])):
                letter = layout[row_idx][col_idx]
                terrain = terrains[letter]()
                tile = RoadTile(col_idx, row_idx, terrain)
                row.append(tile)
            #ajoute la ligne a la grille
            grid.append(row)

        return Circuit(grid)

    def set_block(self, col: int, row: int, block: Block) -> None:
        """place un bloc sur une case du circuit"""
        tile = self.get_tile(col,row)

        if tile is not None:
            tile.block = block
            #reinit le sprite pour afficher le nv sprite
            tile.sprite = None

    def get_block_at_pixel(self, px: float, py: float) -> Block | None:
        """Renvoie le bloc situe aux coordonnees donnees."""

        tile = self.get_tile_at_pixel(px, py)
        if tile is not None:
            return tile.block
        return None