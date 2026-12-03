import pygame
import sys
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    GameState
)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler


class GameController:

    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True
        self.selected_circuit = 1
        self.race_start_time = 0
        self.pause_start_time = 0

    def run(self) -> None:
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)


    def handle_keydown(self, key: int) -> None:
        state = self.model.state

        if state == GameState.MENU:
            self.handle_menu_key(key)
        elif state == GameState.RACING:
            if key == pygame.K_ESCAPE:
                self.pause_start_time = pygame.time.get_ticks()
                self.model.state = GameState.PAUSED
            elif self.model.winner is None:
                if pygame.time.get_ticks() - self.race_start_time >= 3000:

                    #retour au checkpoint du joueur 1
                    if key == pygame.K_r:
                        self.model.respawn_car(self.model.cars[0])

                    #retour au checkpoint du joueur 2
                    elif key == pygame.K_p and len(self.model.cars) > 1:
                        self.model.respawn_car(self.model.cars[1])

        elif state == GameState.PAUSED:
            self.handle_pause_key(key)

        elif state == GameState.CIRCUIT_SELECT:
            self.handle_circuit_select_key(key)
            
    def handle_menu_key(self, key: int) -> None:
        if key == pygame.K_RETURN:
            self.model.training_mode = False
            self.model.state = GameState.CIRCUIT_SELECT
        elif key == pygame.K_e:
            self.model.training_mode = True
            self.model.state = GameState.CIRCUIT_SELECT
        elif key == pygame.K_ESCAPE:
            self.quit()

    def handle_circuit_select_key(self, key: int) -> None:
        if key == pygame.K_UP:
            self.selected_circuit = 1
        elif key == pygame.K_DOWN:
            self.selected_circuit = 2
        elif key == pygame.K_RETURN:
            self.model.load_circuit(self.selected_circuit)
            self.race_start_time = pygame.time.get_ticks() #en ms
            self.model.state = GameState.RACING
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU

    def handle_pause_key(self, key: int) -> None:
        if key == pygame.K_RETURN:
            pause_duration = pygame.time.get_ticks() - self.pause_start_time
            self.race_start_time += pause_duration
            self.model.state = GameState.RACING
        elif key == pygame.K_r:
            self.model.load_circuit(self.selected_circuit)
            self.race_start_time = pygame.time.get_ticks() #en ms
            self.model.state = GameState.RACING
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.CIRCUIT_SELECT

    def update(self) -> None:
        """Met à jour les deux joueurs."""

        if self.model.state != GameState.RACING:
            return

        if self.model.winner is not None:
            return
        
        elapsed_time = pygame.time.get_ticks() - self.race_start_time
        if elapsed_time < 3000:
            return
        self.model.race_time = elapsed_time - 3000

        # Récupère les commandes des deux joueurs
        inputs = self.input_handler.get_inputs()

        # Joueur 1 et 2
        for i, car in enumerate(self.model.cars):
            self.apply_input(car, inputs[i])

        # Met à jour la physique des deux voitures
        self.model.update()

    def apply_input(self, car, player_input) -> None:
        """Applique les commandes du joueur à sa voiture."""

        if player_input['accelerate']:
            car.accelerate()

        if player_input['brake']:
            car.brake()

        if player_input['left']:
            car.turn_left()

        if player_input['right']:
            car.turn_right()

    def render(self) -> None:
        countdown_text = ""

        if self.model.state == GameState.RACING:
            elapsed_time = pygame.time.get_ticks() - self.race_start_time

            if elapsed_time < 3000:
                countdown_text = str(3 - elapsed_time // 1000) 
            elif elapsed_time < 4000:
                countdown_text = "GO !"

        self.view.draw(self.model, self.selected_circuit, countdown_text)

    def quit(self) -> None:
        self.running = False
        pygame.quit()
        sys.exit()
