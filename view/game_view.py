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
        self.countdown_font = pygame.font.SysFont("Arial", 96, bold=True)

    def draw(self, model: GameModel, selected_circuit: int, countdown_text: str) -> None:
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu(model)
        elif model.state == GameState.CIRCUIT_SELECT:
            self._draw_circuit_select(selected_circuit)
        elif model.state == GameState.RACING:
            self._draw_racing(model)
            self._draw_laps(model)
            self._draw_race_time(model)
            if countdown_text:
                text = self.countdown_font.render(countdown_text, True, COLOR_ACCENT)
                center = self.screen.get_rect().center
                self.screen.blit(text, text.get_rect(center=center))
        elif model.state == GameState.PAUSED:
            self._draw_racing(model)
            self._draw_pause_menu()
        pygame.display.flip()

    def _draw_menu(self, model: GameModel) -> None:
        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render(
            "Jeu de course 2D", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [("JOUER (Enter)", GameState.CIRCUIT_SELECT),
                   ("ENTRAINEMENT (E)", GameState.CIRCUIT_SELECT),
                   ("QUITTER (Escape)", None)]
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
        cx = WINDOW_WIDTH // 2

        title = self.font.render("Choisir un circuit", True, COLOR_ACCENT)
        self.screen.blit(title, title.get_rect(center=(cx, 160)))

        options = ["Circuit 1", "Circuit 2"]

        for i, label in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=8)

            color = COLOR_TEXT
            if i + 1 == selected_circuit:
                color = COLOR_ACCENT

            text = self.font.render(label, True, color)
            self.screen.blit(text, text.get_rect(center=rect.center))

        help_text = self.font.render("↑ / ↓ = Choisir   |   Entrée = Valider   |   Échap = Retour", True, COLOR_TEXT)
        self.screen.blit(help_text, help_text.get_rect(center=(cx, 480)))

    def _draw_pause_menu(self) -> None:
        overlay = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))

        cx = WINDOW_WIDTH // 2
        title = self.font.render("Pause", True, COLOR_ACCENT)
        self.screen.blit(title, title.get_rect(center=(cx, 160)))

        options = ["REPRENDRE (Entrée)", "RECOMMENCER (R)", "CIRCUITS (Échap)"]

        for i, label in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)

            color = COLOR_ACCENT if i == 0 else COLOR_TEXT
            text = self.font.render(label, True, color)
            self.screen.blit(text, text.get_rect(center=rect.center))

    def _format_time(self, time_ms: int) -> str:
        minutes = time_ms // 60000
        seconds = (time_ms // 1000) % 60
        hundredths = (time_ms % 1000) // 10
        return f"{minutes:02d}:{seconds:02d}.{hundredths:02d}"

    def _draw_race_time(self, model: GameModel) -> None:
        label = f"Chrono {self._format_time(model.race_time)}"
        text = self.font.render(label, True, COLOR_TEXT)
        position = text.get_rect(midtop=(self.screen.get_width() // 2, 16))
        self.screen.blit(text, position)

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

            if player == 1:
                position = best_text.get_rect(topleft=(16, best_y))
            else:
                position = best_text.get_rect(
                    topright=(self.screen.get_width() - 16, best_y)
                )

            self.screen.blit(best_text, position)

        if model.winner is not None:
            label = f"Joueur {model.winner} a gagné !"
            text = self.font.render(label, True, COLOR_ACCENT)
            center = self.screen.get_rect().center
            self.screen.blit(text, text.get_rect(center=center))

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
