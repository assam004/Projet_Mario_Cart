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
   

        # Création de l'image de la voiture
        self.sprite = self.build_sprite()


    def get_traction(self, terrain):
        """Renvoie la traction selon le terrain."""

        if terrain is not None:
            if terrain.name in TERRAIN_PHYSICS:
                return TERRAIN_PHYSICS[terrain.name]["traction"]

        return 1.0

    
    def accelerate(self, terrain=None) -> None:
        """Accélère selon la traction du terrain."""

        traction = self.get_traction(terrain)

        self.speed += CAR_ACCELERATION * traction
        self.speed = min(self.speed, CAR_MAX_SPEED)

    def brake(self, terrain=None) -> None:
        """Freine selon la traction du terrain."""

        traction = self.get_traction(terrain)

        self.speed -= CAR_ACCELERATION * traction
        self.speed = max(self.speed, -CAR_MAX_REVERSE_SPEED)

    def turn_left(self) -> None:
        """Tourne la voiture vers la gauche."""

        self.angle -= CAR_TURN_SPEED

    def turn_right(self) -> None:
        """Tourne la voiture vers la droite."""

        self.angle += CAR_TURN_SPEED

    def update_position(self, terrain=None) -> None:
        """Met à jour la voiture selon le terrain."""

        grip = CAR_GRIP
        resistance = 1.0

        # Récupère les paramètres du terrain
        if terrain is not None:
            if terrain.name in TERRAIN_PHYSICS:
                params = TERRAIN_PHYSICS[terrain.name]
                grip = params["grip"]
                resistance = params["resistance"]

        # Applique les frottements
        self.speed *= CAR_AIR_FRICTION * resistance


        # Calcule la direction
        angle_rad = math.radians(self.angle)

        target_vx = -math.sin(angle_rad) * self.speed
        target_vy = math.cos(angle_rad) * self.speed

        # Applique l'adhérence
        self.vx += (target_vx - self.vx) * grip
        self.vy += (target_vy - self.vy) * grip

        # Déplace la voiture
        self.x += self.vx
        self.y += self.vy


    def build_sprite(self) -> pygame.Surface:
        """Crée l'image de la voiture."""

        surf = pygame.Surface((CAR_WIDTH + 12, CAR_HEIGHT), pygame.SRCALPHA)
        decalage = 6

        # Roues arrière
        pygame.draw.rect(surf, (20, 20, 20), (0, 8, 8, 12))
        pygame.draw.rect(surf, (20, 20, 20), (CAR_WIDTH + 4, 8, 8, 12))

        # Roues avant
        pygame.draw.rect(surf, (20, 20, 20), (0, CAR_HEIGHT - 20, 8, 12))
        pygame.draw.rect(surf, (20, 20, 20), (CAR_WIDTH + 4, CAR_HEIGHT - 20, 8, 12))

        # Carrosserie
        pygame.draw.rect(
            surf, self.color,
            (decalage, 0, CAR_WIDTH, CAR_HEIGHT),
            border_radius=5
        )

        # Pare-brise
        pygame.draw.rect(
            surf, (100, 200, 255),
            (decalage + 5, CAR_HEIGHT - 17, CAR_WIDTH - 10, 10),
            border_radius=2
        )

        # Phares avant
        pygame.draw.rect(surf, (255, 255, 0), (decalage + 3, CAR_HEIGHT - 5, 6, 4))
        pygame.draw.rect(surf, (255, 255, 0), (decalage + CAR_WIDTH - 9, CAR_HEIGHT - 5, 6, 4))

        # Feux arrière
        pygame.draw.rect(surf, (50, 50, 50), (decalage + 3, 2, 6, 4))
        pygame.draw.rect(surf, (50, 50, 50), (decalage + CAR_WIDTH - 9, 2, 6, 4))

        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Retourne l'image de la voiture avec son orientation."""

        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))

        return rotated, rect