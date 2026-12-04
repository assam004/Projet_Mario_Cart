import pygame
from constants import TILE_SIZE
from model.terrain import Terrain, Road
from model.block import Block, CheckpointBlock, BoostBlock


class RoadTile:
    """Une case du circuit avec un terrain et un bloc opt"""
    def __init__(self, col: int, row: int, terrain: Terrain | None = None, block: Block |None = None):
        self.col = col
        self.row = row
        self.block = block
        self.sprite: pygame.Surface | None = None

        #utilise la route comme terrain pas defaut
        if terrain is None:
            self.terrain = Road()
        else:
            self.terrain = terrain 

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """  retourne la representation graphique de la case.  """

        #reutilise le sprite s'il exite avec la bonne taille
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite

        #dessine la case de la couleur du terrain + bordure
        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(self.terrain.color)
        pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)

        if isinstance(self.block, CheckpointBlock):
            # Checkpoint sur toute la case
            surface.fill(self.block.color)

        elif isinstance(self.block, BoostBlock):
            # Boost orange
            pygame.draw.rect(
                surface, self.block.color,
                (4, 4, tile_size - 8, tile_size - 8)
            )

            # Premier chevron
            pygame.draw.lines(
                surface, (255, 255, 255), False,
                [(14, 20), (25, 32), (14, 44)], 4
            )

            # Deuxième chevron
            pygame.draw.lines(
                surface, (255, 255, 255), False,
                [(30, 20), (41, 32), (30, 44)], 4
            )

        elif self.block is not None:
            pygame.draw.rect(
                surface, self.block.color,
                (10, 10, tile_size - 20, tile_size - 20)
            )
        #memorise le sprite pour pas le recreer
        self.sprite = surface
        return self.sprite
