import pygame
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    GameState
)
from model.game_model import GameModel


class GameView:

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.countdown_font = pygame.font.SysFont("Arial", 96, bold=True) #on crée une grande police en gras(bold) pour les chiffres et le GO!

    def draw(self, model: GameModel, selected_circuit: int, countdown_text: str) -> None:
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu(model)
        elif model.state == GameState.CIRCUIT_SELECT: #si en mode choix du circuit
            self._draw_circuit_select(selected_circuit) #on affiche ce menu
        elif model.state == GameState.RACING:
            self._draw_racing(model)
            self._draw_laps(model) #si la course est finie, on affiche les tours, les meilleurs temps et le résultat
            self._draw_race_time(model) #on affiche le chrono
            if countdown_text: #si un texte a été transmis
                text = self.countdown_font.render(countdown_text, True, COLOR_ACCENT) #on crée une surface qui contient le texte
                center = self.screen.get_rect().center #on recup le centre de la fenêtre
                self.screen.blit(text, text.get_rect(center=center)) #on place le texte au centre, par dessus l'écran de course
        elif model.state == GameState.PAUSED: #si en mode pause
            self._draw_racing(model) #on redessine la piste et les voitures à leur position
            self._draw_pause_menu() #et on affiche le menu de pause par dessus l'écran de la course
        pygame.display.flip()

    def _draw_menu(self, model: GameModel) -> None:
        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render(
            "Jeu de course 2D", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [("JOUER (Enter)", GameState.CIRCUIT_SELECT), #entrée ouvre le choix du circuit
                   ("ENTRAINEMENT (E)", GameState.CIRCUIT_SELECT), #E pareil, mais en entraînement
                   ("QUITTER (Escape)", None)] #echap quitte le jeu
        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

    def _draw_circuit_select(self, selected_circuit: int) -> None:
        cx = WINDOW_WIDTH // 2 #on recup le milieu horizontal de la fenêtre

        title = self.font.render("Choisir un circuit", True, COLOR_ACCENT) #on prépare le titre
        self.screen.blit(title, title.get_rect(center=(cx, 160))) #on l'affiche à la hauteur 160

        options = ["Circuit 1", "Circuit 2"] #on définit le nom des deux circuits

        for i, label in enumerate(options): #on recup le nom et l'indice de chaque circuit
            y = 320 + i * 80 #on espace chaque bouton de 80pxs à partir de la hauteur 320
            rect = pygame.Rect(cx - 140, y - 25, 280, 50) #on centre un bouton de 280pxs*50pxs autour de (cx,y)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8) #on dessine le fond du bouton
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=8) #on dessine une bordure de 2pxs

            color = COLOR_TEXT #on utilise la couleur normale par défaut
            if i + 1 == selected_circuit: #si on est sur le circuit sélectionné (on ajoute 1 car les circuits sont 1et 2 alors que les indices démarrent à 0)
                color = COLOR_ACCENT #on change de couleur le circuit selectionné

            text = self.font.render(label, True, color) #on prépare le texte avec la couleur choisie
            self.screen.blit(text, text.get_rect(center=rect.center)) #on le centre à l'intérieur du bouton

        help_text = self.font.render("↑ / ↓ = Choisir   |   Entrée = Valider   |   Échap = Retour", True, COLOR_TEXT) #on prépare l'aide qui s'affichera en dessous
        self.screen.blit(help_text, help_text.get_rect(center=(cx, 480))) #on l'affiche en dessous des deux boutons

    def _draw_pause_menu(self) -> None:
        overlay = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA) #on crée une surface transparente de la taille de la fenêtre
        overlay.fill((0, 0, 0, 180)) #on la remplit de noir avec une opacité (transparence) de 180 sur 255 (on verra le fond)
        self.screen.blit(overlay, (0, 0)) #on l'affiche à partir du coin en haut à gauche

        cx = WINDOW_WIDTH // 2 #milieu horizontal
        title = self.font.render("Pause", True, COLOR_ACCENT) #on prépare le titre
        self.screen.blit(title, title.get_rect(center=(cx, 160))) #on l'affiche au centre à la hauteur 160

        options = ["REPRENDRE (Entrée)", "RECOMMENCER (R)", "CIRCUITS (Échap)"] #on définit les différentes actions de pause

        for i, label in enumerate(options): #on recup l'indice et le texte de chaque action
            y = 320 + i * 80 #on place les boutons à 80pxs les uns des autres à partir de 320
            rect = pygame.Rect(cx - 140, y - 25, 280, 50) #rectangle centré de 280*50pxs
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8) #fond du bouton
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,rect, 2, border_radius=8) #bordure de 2pxs

            color = COLOR_ACCENT if i == 0 else COLOR_TEXT #on met en différente couleur la première action( entrée pour reprendre)
            text = self.font.render(label, True, color) #on prépare le texte de l'action
            self.screen.blit(text, text.get_rect(center=rect.center)) #on l'affiche au centre du bouton

    def _format_time(self, time_ms: int) -> str:
        minutes = time_ms // 60000 # 1min = 60s = 60000ms
        seconds = (time_ms // 1000) % 60 # on convertit en secondes et on garde que les secondes<60
        hundredths = (time_ms % 1000) // 10 #pareil pour les centièmes mais en dessous de 100 cette fois-ci
        return f"{minutes:02d}:{seconds:02d}.{hundredths:02d}" #on formate le temps avec au moins deux chiffres pour chaque valeur

    def _draw_race_time(self, model: GameModel) -> None:
        label = f"Chrono {self._format_time(model.race_time)}" #on formate et on ajoute le temps de course
        text = self.font.render(label, True, COLOR_TEXT) #on prépare la surface de texte
        position = text.get_rect(midtop=(self.screen.get_width() // 2, 16)) #on centre le haut du texte à 16pxs du haut
        self.screen.blit(text, position) #on affiche (en haut au centre)

    def _draw_laps(self, model: GameModel) -> None:
        for player, car in enumerate(model.cars, start=1):
            best_y = 16

            if not model.training_mode:
                lap = min(car.completed_laps, model.total_laps)
                label = f"J{player} — Tour {lap}/{model.total_laps}"
                text = self.font.render(label, True, COLOR_TEXT)

                if player == 1:
                    position = text.get_rect(topleft=(16, 16))
                else:
                    position = text.get_rect(
                        topright=(self.screen.get_width() - 16, 16)
                    )

                self.screen.blit(text, position)
                best_y = position.bottom + 4

            best_time = "--"
            if car.best_lap_time is not None:
                best_time = self._format_time(car.best_lap_time)

            best_text = self.font.render(
                f"J{player} — Meilleur : {best_time}", True, COLOR_TEXT
            )

            if player == 1: #pour le joueur 1
                position = best_text.get_rect(topleft=(16, best_y)) #on place son record à gauche
            else: #pour le joueur 2
                position = best_text.get_rect(topright=(self.screen.get_width() - 16, best_y)) #à droite

            self.screen.blit(best_text, position) #on l'affiche

        if model.winner is not None: #si quelqu'un a gagné
            label = f"Joueur {model.winner} a gagné !" #on prépare le message du gagnant
            text = self.font.render(label, True, COLOR_ACCENT) #on lui met la couleur
            center = self.screen.get_rect().center #on recup le centre de la fenêtre
            self.screen.blit(text, text.get_rect(center=center)) #on affiche

    def _draw_racing(self, model: GameModel) -> None:

        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        if model.circuit is None:
            return
                # Affiche les deux voitures
        for car in model.cars:
            surf, rect = car.get_rotated_sprite()
            self.screen.blit(surf, rect)
