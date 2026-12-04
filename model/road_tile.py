import pygame
from constants import TILE_SIZE
from model.terrain import Terrain, Road
from model.block import Block, CheckpointBlock, BoostBlock, StartBlock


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
         # Cadre jaune du checkpoint
            pygame.draw.rect(
                surface, self.block.color,
                (8, 8, tile_size - 16, tile_size - 16), 5
            )

        elif isinstance(self.block, BoostBlock):

            # Direction des chevrons
            if self.block.direction == "left":
                chevron1 = [(50, 20), (39, 32), (50, 44)]
                chevron2 = [(34, 20), (23, 32), (34, 44)]

            else:
                chevron1 = [(14, 20), (25, 32), (14, 44)]
                chevron2 = [(30, 20), (41, 32), (30, 44)]

            # Dessin des deux chevrons
            pygame.draw.lines(
                surface, (255, 165, 0), False, chevron1, 5
            )

            pygame.draw.lines(
                surface, (255, 165, 0), False, chevron2, 5
            )
        elif isinstance(self.block, StartBlock):
            # Damier noir et blanc
            taille = 8

            for y in range(0, tile_size, taille):
                for x in range(0, tile_size, taille):

                    if (x // taille + y // taille) % 2 == 0:
                        couleur = (255, 255, 255)
                    else:
                        couleur = (0, 0, 0)

                    pygame.draw.rect(
                        surface, couleur,
                        (x, y, taille, taille)
                    )

        elif self.block is not None:
            pygame.draw.rect(
                surface, self.block.color,
                (10, 10, tile_size - 20, tile_size - 20)
            )
        #memorise le sprite pour pas le recreer
        self.sprite = surface
        return self.sprite
