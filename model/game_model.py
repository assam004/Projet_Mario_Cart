from constants import GameState
from model.car import Car
from model.circuit import Circuit
from model.block import BoostBlock, CheckpointBlock, FinishBlock


class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []


    def load_circuit(self, circuit_id: int = 1) -> None:
        """charge le circuit creer"."""

        if circuit_id == 1:
            layout = [
                "VVVVVVVVVVVVVVVV",
                "VGGGGGGGGGGGGGGV",
                "VGRRRRRRRRRRRGGV",
                "VGRRRRRRRRRRRGGV",
                "VGRRGGGGGGGRRGGV",
                "VGRRGGGGGGGRRGGV",
                "VGDDGGGGGGGRRGGV",
                "VGDDGGGGGGGRRGGV",
                "VGRRRRRRRRRRRGGV",
                "VGRRRRRRRRRRRGGV",
                "VGGGGGGGGGGGGGGV",
                "VVVVVVVVVVVVVVVV"]

        elif circuit_id == 2:
            layout = [
                "VVVVVVVVVVVVVVVV",
                "VGGGGGGGGGGGGGGV",
                "VGRRRRRRRRRRRGGV",
                "VGRRRRRRRRRRRGGV",
                "VGRRGGGGGGGIIGGV",
                "VGRRGGGGGGGIIGGV",
                "VGRRGGGGGGGIIGGV",
                "VGRRGGGGGGGRRGGV",
                "VGRRRRDDDRRRRGGV",
                "VGRRRRDDDRRRRGGV",
                "VGGGGGGGGGGGGGGV",
                "VVVVVVVVVVVVVVVV"]

        else:
            raise ValueError("Circuit inconnu")

        self.circuit = Circuit.from_layout(layout)

        #placement des blocs de boost et du checkpoint 1
        for col in range(2, 4):
            self.circuit.set_block(col, 4, BoostBlock())
            self.circuit.set_block(col, 8, CheckpointBlock(1))

        # placement du checkpoint 2
        for col in range(11, 13):
            self.circuit.set_block(col, 7, CheckpointBlock(2))

        #placement de la ligne d'arrivée
        for row in range(2, 4):
            self.circuit.set_block(7, row, FinishBlock())

        self.spawn_car()


    def spawn_car(self) -> None:
        """Place les deux voitures au debut."""

        self.cars = [
            Car(7, 2),  #player 1
            Car(7, 3)   #player 2
        ]
        for car in self.cars:
            car.angle = 90.0

    def update(self) -> None:
        """Met à jour les deux voitures selon leur terrain."""

        if self.state != GameState.RACING or self.circuit is None:
            return

        #Parcourt les deux voitures
        for car in self.cars:

            #recup le terrain sous chaque voiture
            terrain = self.circuit.get_terrain_at_pixel(
                car.x, car.y
            )
            #recup le bloc sous la voiture
            block = self.circuit.get_block_at_pixel(car.x, car.y)

            # Applique le boost
            if isinstance(block, BoostBlock):
                car.speed = max(car.speed, 8.0)
            # Met à jour la physique de chaque voiture
            car.update_position(terrain)