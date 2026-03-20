import jvm
import random
from jpype import JImplements, JOverride
from l3s6.projet.star.robot import IPythonCallback, PlayerViewPython
from l3s6.projet.star.interaction.view import PlayerView
from game_manager import GameManager
from player import Player

@JImplements(IPythonCallback)
class RobotView:
    def __init__(self, ip_address, port, id):
        self.ip_address = ip_address
        self.port = port
        self.id = id
        self.player = Player("ROBOT", 8)
        self.game_manager = GameManager(self.player)

        self.delegate = PlayerViewPython(ip_address, port, id, self)

    @JOverride
    def updateOnOffer(self, id, player, tile):
        if self.player.get_id() != id:
            return

        move = self.game_manager.get_tile_placement(tile)
        if move is None:
            return

        orientation, x, y = move

        if not self.game_manager.should_place_meeple(tile):
            self.delegate.send("PLACES", self.player.get_id(), orientation, x, y)
            return

        meeple_placement = self.game_manager.get_meeple_placement(tile, orientation)
        if meeple_placement is None:
            return

        direction, zone_index = meeple_placement
        self.delegate.send("PLACES", self.id, orientation, x, y, direction, zone_index)


    @JOverride
    def updateOnPlace(self, id, player, tile, orientation, x, y):
        if id != "ARB":
            return

        self.game_manager.place_tile(x, y, tile, orientation)


if __name__ == '__main__':
    RobotView("localhost", 3000, "ROBOT");