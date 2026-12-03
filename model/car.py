import pygame
import math

from constants import (
    CAR_ACCELERATION,
    CAR_WIDTH,
    CAR_HEIGHT,
    TILE_SIZE,
    CAR_MAX_SPEED,
    CAR_MAX_REVERSE_SPEED,
    CAR_AIR_FRICTION,
    CAR_TURN_SPEED,
    CAR_GRIP,
    TERRAIN_PHYSICS
)


class Car:
    """Représente une voiture et gère ses déplacements."""

    def __init__(self, start_col: int, start_row: int, color=(255, 0, 0)):
        """Initialise la position et les propriétés de la voiture."""

        # Position de départ au centre de la case
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2

        #couleur
        self.color = color

        # Vitesse et orientation initiales
        self.speed: float = 0.0
        self.angle: float = 0.0

        # Vitesse horizontale et verticale
        self.vx: float = 0.0
        self.vy: float = 0.0   
        self.motor = True
        self.frein = True
        self.direction = True     

        # Création de l'image de la voiture
        self.sprite = self.build_sprite()

    def accelerate(self) -> None:
        """Augmente la vitesse si le moteur est actif."""

        if self.motor:
            self.speed += CAR_ACCELERATION
            self.speed = min(self.speed, CAR_MAX_SPEED)

    def brake(self) -> None:
        """Freine si le freinage est actif."""

        if self.frein:
            self.speed -= CAR_ACCELERATION
            self.speed = max(self.speed, -CAR_MAX_REVERSE_SPEED)

    def turn_left(self) -> None:
        """Tourne à gauche si la direction est active."""

        if self.direction:
            self.angle -= CAR_TURN_SPEED

    def turn_right(self) -> None:
        """Tourne à droite si la direction est active."""

        if self.direction:
            self.angle += CAR_TURN_SPEED
            
    def reset_commands(self) -> None:
        """Réactive toutes les commandes de la voiture."""

        self.motor = True
        self.frein = True
        self.direction = True
    def update_position(self, terrain=None) -> None:
         """Met à jour la voiture selon le terrain."""

         # Valeurs par défaut
         friction = CAR_AIR_FRICTION
         grip = CAR_GRIP

        # Récupère les coefficients du terrain
         if terrain is not None:
            if terrain.name in TERRAIN_PHYSICS:
                params = TERRAIN_PHYSICS[terrain.name]
                friction = params["friction"]
                grip = params["grip"]

          # Applique les frottements
         self.speed *= friction

          # Arrête la voiture si sa vitesse est très faible
         if abs(self.speed) < 0.01:
            self.speed = 0

         # Convertit l'angle en radians
         angle_rad = math.radians(self.angle)

         # Calcule les vitesses souhaitées
         target_vx = -math.sin(angle_rad) * self.speed
         target_vy = math.cos(angle_rad) * self.speed

         # Applique l'adhérence du terrain
         self.vx += (target_vx - self.vx) * grip
         self.vy += (target_vy - self.vy) * grip

         # Déplace la voiture
         self.x += self.vx
         self.y += self.vy


    def build_sprite(self) -> pygame.Surface:
        """Crée l'image de la voiture avec un avant et un arrière visibles."""

        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)

        # Carrosserie rouge
        # Carrosserie de la voiture
        pygame.draw.rect(
            surf, self.color,
            (0, 0, CAR_WIDTH, CAR_HEIGHT),
            border_radius=5
        )

        # Pare-brise bleu à l'avant de la voiture
        pygame.draw.rect(
            surf, (100, 200, 255),
            (5, CAR_HEIGHT - 17, CAR_WIDTH - 10, 10),
            border_radius=2
        )

        # Phares avant jaunes
        pygame.draw.rect(surf, (255, 255, 0), (3, CAR_HEIGHT - 5, 6, 4))
        pygame.draw.rect(surf, (255, 255, 0), (CAR_WIDTH - 9, CAR_HEIGHT - 5, 6, 4))

        # Feux arrière noirs
        pygame.draw.rect(surf, (50, 50, 50), (3, 2, 6, 4))
        pygame.draw.rect(surf, (50, 50, 50), (CAR_WIDTH - 9, 2, 6, 4))

        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Retourne l'image de la voiture avec son orientation."""

        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))

        return rotated, rect