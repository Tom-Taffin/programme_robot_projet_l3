import jvm
from jpype import JImplements, JOverride, JClass
from l3s6.projet.star.robot import IPythonCallback
from game_manager import GameManager
from player import Player
import time

@JImplements(IPythonCallback)
class PythonCallback:
    def __init__(self, robot_view):
        self.robot_view = robot_view

    @JOverride
    def updateOnOffer(self, id, player, tile):
        self.robot_view.updateOnOffer(id, player, tile)

    @JOverride
    def updateOnPlace(self, id, player, orientation, x, y):
        self.robot_view.updateOnPlace(id, player, orientation, x, y)

class RobotView:
    def __init__(self, ip_address, port, id):
        PlayerViewPython = JClass("l3s6.projet.star.robot.PlayerViewPython")
        self.ip_address = ip_address
        self.port = port
        self.id = id
        self.player = Player("ROBOT", 8)
        self.game_manager = GameManager(self.player)

        callback = PythonCallback(self)
        self.delegate = PlayerViewPython(ip_address, port, id, callback)
        self.delegate.send("PLAYS")

    @JOverride
    def updateOnOffer(self, id, player, tile):
        print(id, player, tile)
        if id != "arbitre":
            return

        self.game_manager.save_last_drawn_tile(tile)
        print("tuile sauvegardée")
        print(self.player.get_id() != player)

        if self.player.get_id() != player:
            return

        print("Je passe devant")

        if self.game_manager.should_place_meeple(tile):
            move = self.game_manager.get_meeple_placement(tile)

            if move is None:
                return

            orientation, x, y, direction, zone_index = move
            self.delegate.send("PLACES", self.id, orientation, x, y, direction, zone_index)
        else:
            move = self.game_manager.get_tile_placement(tile)

            if move is None:
                return

            orientation, x, y = move
            self.delegate.send("PLACES", self.player.get_id(), orientation, x, y)


    @JOverride
    def updateOnPlace(self, id, player, orientation, x, y):
        if id != "arbitre":
            return

        self.game_manager.place_tile(orientation, x, y)


if __name__ == '__main__':
    robot = RobotView("localhost", 3000, "ROBOT")

    while True:
        time.sleep(1)