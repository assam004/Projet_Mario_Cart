import pygame
from constants import TILE_SIZE
from model.terrain import Terrain, Road
from model.block import Block


class RoadTile:

    def __init__(self, col: int, row: int, terrain: Terrain | None = None, block: Block |None = None):
        self.col = col
        self.row = row
        self.block = block
        self.sprite: pygame.Surface | None = None

        if terrain is None:
            self.terrain = Road()
        else:
            self.terrain = terrain 

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(self.terrain.color)
        pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)

        if self.block is not None:
            pygame.draw.rect(
                surface,
                self.block.color,
                (10, 10, tile_size - 20, tile_size - 20)
            )

        self.sprite = surface
        return self.sprite
