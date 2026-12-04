from constants import GameState
from model.car import Car
from model.circuit import Circuit, create_circuit
from model.block import BoostBlock, CheckpointBlock, FinishBlock, StartBlock


class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []
        self.total_laps = 10 #on fixe le nombre de tours pour gagner
        self.winner = None #au début, pas de vainqueur
        self.race_time = 0 #on initialise le chrono de la course à 0ms
        self.training_mode = False #par défaut, on se met en mode course normale

    def load_circuit(self, circuit_id: int = 1) -> None:
        """Charge le circuit choisi et place les voitures."""

        self.circuit = create_circuit(circuit_id)
        self.spawn_car()


    def spawn_car(self) -> None:
        """Place les deux voitures au debut."""

        self.race_time = 0 #RAZ du chrono à chaque lancement ou redémarrage
        self.winner = None #on remet à None au cas où ce ne serait pas la première session

        self.cars = []

        #parcours les cases du circuit
        for row in self.circuit.grid:
            for tile in row:
                #recherche les blocs de depart
                if isinstance(tile.block, StartBlock):
                    #place la voiture rouge du joueur 1
                    if tile.block.number == 1:
                        self.cars.append(Car(tile.col, tile.row, (255, 0, 0)))
                    #place la voiture bleue sauf en mode entrainement
                    elif tile.block.number == 2 and not self.training_mode:
                        self.cars.append(Car(tile.col, tile.row, (0, 0, 255)))

        for car in self.cars: #on initialise les données de départ des voitures
            car.angle = 90.0 #pour que la voiture soit vers la gauche au départ
            car.completed_laps = 0 #au début, 0 tour terminé
            car.lap_start_time = 0 #le premier tour commence à 0ms
            car.best_lap_time = None #pas de meilleur tour avant d'avoir fini un tour

            car.last_checkpoint = 0
            car.checkpoint_x = car.x
            car.checkpoint_y = car.y
            car.checkpoint_angle = car.angle

    def respawn_car(self, car: Car) -> None:
        """Replace la voiture au dernier checkpoint valide."""

        car.x = car.checkpoint_x
        car.y = car.checkpoint_y
        car.angle = car.checkpoint_angle

        #réinitialise les vitesses
        car.speed = 0.0
        car.vx = 0.0
        car.vy = 0.0

    def update(self) -> None:
        """Met à jour les deux voitures selon leur terrain."""

        if self.state != GameState.RACING or self.circuit is None:
            return
        if self.winner is not None: #si on a un vainqueur
            return #on arrête la simulation

        #Parcourt les deux voitures
        for player, car in enumerate(self.cars, start=1): #on associe à chaque voiture son numéro (1 ou 2)

            #recup le terrain sous chaque voiture
            terrain = self.circuit.get_terrain_at_pixel(
                car.x, car.y
            )
            #recup le bloc sous la voiture
            block = self.circuit.get_block_at_pixel(car.x, car.y)

            #applique le boost
            if isinstance(block, BoostBlock):
                car.speed = max(car.speed, 8.0)

            if isinstance(block, CheckpointBlock):
                if block.number == car.last_checkpoint + 1:
                    car.last_checkpoint = block.number
                    car.checkpoint_x = car.x
                    car.checkpoint_y = car.y
                    car.checkpoint_angle = car.angle

            # Met à jour la physique de chaque voiture
            car.update_position(terrain)

            # Verifie le terrain apres le deplacement
            new_terrain = self.circuit.get_terrain_at_pixel(
                car.x, car.y
            )

            #retour au dernier checkpoint si chute
            if new_terrain is None or new_terrain.name == "void":
                self.respawn_car(car)
                continue #après une réapparition, on passe à la voiture suivante
            finish_block = self.circuit.get_block_at_pixel(car.x,car.y) #on recup le bloc sur lequel est la voiture

            if isinstance(finish_block, StartBlock) and car.last_checkpoint == 2: #si on est sur la ligne de départ(arrivée) et qu'on a passé les deux checkpoints
                lap_time = self.race_time - car.lap_start_time #durée du tour = durée de la course - durée jusqu'au début du tour
                if car.best_lap_time is None or lap_time < car.best_lap_time: #si on a pas encore de meilleur tour ou que le tour est plus rapide que le meilleur tour
                    car.best_lap_time = lap_time #on actualise le meilleur tour

                car.lap_start_time = self.race_time #on récup le temps du chrono au début du tour
                car.last_checkpoint = 0 #RAZ du passage sur les checkpoints
                car.checkpoint_x = car.x #position horizontale du nouveau point de respawn
                car.checkpoint_y = car.y #position verticale du nouveau point de respawn
                car.checkpoint_angle = car.angle #angle du nouveau point de respawn

                if not self.training_mode: #si on est pas en entraînement
                    car.completed_laps += 1 #on actualise le nombre de tours
                    if car.completed_laps == self.total_laps: #si on a fini les 10 tours
                        self.winner = player #on prend le numéro du gagnant
                        return #on return quand un joueur gagne