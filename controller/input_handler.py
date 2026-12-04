import pygame


MAPPING = {
    pygame.K_UP: "accelerate",
    pygame.K_DOWN: "brake",
    pygame.K_LEFT: "left",
    pygame.K_RIGHT: "right"
}


import pygame


class InputHandler:

    def get_inputs(self) -> list[dict]:
        """Récupère les commandes des deux joueurs."""

        keys = pygame.key.get_pressed()

        # Commandes du joueur 1
        p1 = {
            "accelerate": keys[pygame.K_z] or keys[pygame.K_w], #on rajoute le or pour donner le choix d'utiliser z OU w
            "brake": keys[pygame.K_s],
            "left": keys[pygame.K_q] or keys[pygame.K_a], #pareil pour q OU a
            "right": keys[pygame.K_d]
        }

        # Commandes du joueur 2
        p2 = {
            "accelerate": keys[pygame.K_UP],
            "brake": keys[pygame.K_DOWN],
            "left": keys[pygame.K_LEFT],
            "right": keys[pygame.K_RIGHT]
        }

        return [p1, p2]