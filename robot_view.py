import jpype
import jpype.imports
from jpype.types import *

from l3s6.projet.star.interaction.view import PlayerView
import board_manager

jpype.startJVM(classpath=["../carcassonne_connection_library/target/reflector-interaction-1.0-SNAPSHOT.jar"])

class RobotView:
    def __init__(self, ip_adress, port, id):
        self.ip_adress = ip_adress
        self.port = port
        self.id = id
        self.board_manager = BoardManager()

        self.delegate = PlayerView(ipAddress, port, id)

    def updateOnOffers(self, id, player, tile):
        if self.id != id:
            return

    def updateOnPlaces(self, id, player, tile, orientation, x, y):
        if id != "ARB":
            return

        self.board_manager.placeTile(x, y, tile, orientation)
