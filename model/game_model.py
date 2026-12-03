from constants import GameState
from model.car import Car
from model.circuit import Circuit, create_circuit
from model.block import BoostBlock, CheckpointBlock, FinishBlock, StartBlock


class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []
        self.total_laps = 10
        self.winner = None
        self.race_time = 0
        self.training_mode = False

    def load_circuit(self, circuit_id: int = 1) -> None:
        """Charge le circuit choisi et place les voitures."""

        self.circuit = create_circuit(circuit_id)
        self.spawn_car()


    def spawn_car(self) -> None:
        """Place les deux voitures au debut."""

        self.race_time = 0
        self.winner = None

        self.cars = []#liste des voitures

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

        for car in self.cars:
            car.angle = 90.0
            car.completed_laps = 0
            car.lap_start_time = 0
            car.best_lap_time = None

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
        if self.winner is not None:
            return

        #Parcourt les deux voitures
        for player, car in enumerate(self.cars, start=1):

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

                    print("Checkpoint valide :", block.number)

            # Met à jour la physique de chaque voiture
            car.update_position(terrain)

            # Verifie le terrain apres le deplacement
            new_terrain = self.circuit.get_terrain_at_pixel(
                car.x, car.y
            )

            #retour au dernier checkpoint si chute
            if new_terrain is None or new_terrain.name == "void":
                self.respawn_car(car)
                continue
            finish_block = self.circuit.get_block_at_pixel(car.x,car.y)

            if isinstance(finish_block, FinishBlock) and car.last_checkpoint == 2:
                lap_time = self.race_time - car.lap_start_time
                if car.best_lap_time is None or lap_time < car.best_lap_time:
                    car.best_lap_time = lap_time

                car.lap_start_time = self.race_time
                car.last_checkpoint = 0
                car.checkpoint_x = car.x
                car.checkpoint_y = car.y
                car.checkpoint_angle = car.angle

                if not self.training_mode:
                    car.completed_laps += 1
                    if car.completed_laps == self.total_laps:
                        self.winner = player
                        return