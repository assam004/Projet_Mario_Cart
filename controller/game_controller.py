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
        self.selected_circuit = 1 #on initialise la valeur du premier circuit par défaut
        self.race_start_time = 0 #on initialise à 0 le chrono du compte à rebours de début dee course
        self.pause_start_time = 0 #on initialise à 0 le chrono de la pause pour pouvoir le soustraire plus tard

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

        elif state == GameState.RACING: #si on est en course
            if key == pygame.K_ESCAPE: #si on appuie echap (pause)
                self.pause_start_time = pygame.time.get_ticks() #on démarre le chrono
                self.model.state = GameState.PAUSED #on affiche le menu pause

        elif state == GameState.PAUSED: #si on est en pause
            self.handle_pause_key(key) #la touche qu'on fera est transmise à la méthode handle_pause_key

        elif state == GameState.CIRCUIT_SELECT: #si on est en sélection de circuit
            self.handle_circuit_select_key(key) #pareil pour handle_circuit_select_key
            
    def handle_menu_key(self, key: int) -> None:
        if key == pygame.K_RETURN: #si entrée (course)
            self.model.training_mode = False #pas d'entraînement
            self.model.state = GameState.CIRCUIT_SELECT #on ouvre le menu de sélection de circuit
        elif key == pygame.K_e: #si E (entraînement)
            self.model.training_mode = True #entraînement
            self.model.state = GameState.CIRCUIT_SELECT #on ouvre le menu de sélection de circuit aussi
        elif key == pygame.K_ESCAPE:
            self.quit()

    def handle_circuit_select_key(self, key: int) -> None:
        if key == pygame.K_UP: #si flèche du haut
            self.selected_circuit = 1 #on sélectionne circuit 1
        elif key == pygame.K_DOWN: #si flèche du bas 
            self.selected_circuit = 2 #on sélectionne circuit 2
        elif key == pygame.K_RETURN: #si entrée
            self.model.load_circuit(self.selected_circuit) #on charge le circuit choisi
            self.race_start_time = pygame.time.get_ticks() #on lance le compte à rebours en ms
            self.model.state = GameState.RACING #écran de course
        elif key == pygame.K_ESCAPE: #si echap
            self.model.state = GameState.MENU #on revient au menu

    def handle_pause_key(self, key: int) -> None: #dans la pause
        if key == pygame.K_RETURN: #si entrée
            pause_duration = pygame.time.get_ticks() - self.pause_start_time #la durée de la pause correspond à la différence entre le chrono total et celui jusqu'au déclenchement de la pause
            self.race_start_time += pause_duration #on ajoute au compte à rebours la durée de la pause car on veut les supprimer toutes les deux
            self.model.state = GameState.RACING #on repart en mode course
        elif key == pygame.K_r: #si on appuie R
            self.model.load_circuit(self.selected_circuit) #on relance le circuit (réinitialisation)
            self.race_start_time = pygame.time.get_ticks() #on relance le compte à rebours en ms
            self.model.state = GameState.RACING #mode course
        elif key == pygame.K_ESCAPE: #si echap
            self.model.state = GameState.CIRCUIT_SELECT #on retourne en sélection de circuit

    def update(self) -> None:
        """Met à jour les deux joueurs."""

        if self.model.state != GameState.RACING:
            return

        if self.model.winner is not None: #si un joueur a gagné 
            return #on arrête d'actualiser les commandes et le chrono
        
        elapsed_time = pygame.time.get_ticks() - self.race_start_time #temps écoulé depuis le début
        if elapsed_time < 3000: #tant qu'il est inférieur à 3000ms (3s)
            return #on quitte la méthode pour ne pas lire les commandes des voitures (pour pas qu'on puisse bouger pendant le compte à rebours)
        self.model.race_time = elapsed_time - 3000 #on retire le temps du compte à rebours pour avoir un chrono qui démarre à go

        # Récupère les commandes des deux joueurs
        inputs = self.input_handler.get_inputs()

        for i, car in enumerate(self.model.cars): #on associe chaque voiture aux commandes de son joueur
          terrain = self.model.circuit.get_terrain_at_pixel(car.x, car.y)
          self.apply_input(car, inputs[i], terrain)

        # Met à jour la physique des deux voitures
        self.model.update()

    def apply_input(self, car, player_input, terrain) -> None:
        """Applique les commandes du joueur à sa voiture."""

        if player_input['accelerate']:
            car.accelerate(terrain)

        if player_input['brake']:
            car.brake(terrain)

        if player_input['left']:
            car.turn_left()

        if player_input['right']:
            car.turn_right()

    def render(self) -> None:
        countdown_text = "" #chaîne vide au départ

        if self.model.state == GameState.RACING: #si en course
            elapsed_time = pygame.time.get_ticks() - self.race_start_time #on calcule encore le temps écoulé depuis le début de la course

            if elapsed_time < 3000: # si on est en dessous de 3000ms(3s)
                countdown_text = str(3 - elapsed_time // 1000) #notre countdown_text prend les valeurs 3 puis 2 puis 1 (exemple au bout de 2s, 2000ms//1000=2 -> 3-2=1, on veut afficher 1)
            elif elapsed_time < 4000: #durant la 3ème seconde 
                countdown_text = "GO !" #on affiche pas un chiffre mais "GO!"

        self.view.draw(self.model, self.selected_circuit, countdown_text) #on donne à view.draw l'état du jeu, le circuit sélectionné et le countdown_text

    def quit(self) -> None:
        self.running = False
        pygame.quit()
        sys.exit()
