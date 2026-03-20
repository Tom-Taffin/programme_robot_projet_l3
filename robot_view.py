import jvm
import random
from jpype import JImplements, JOverride
from l3s6.projet.star.robot import IPythonCallback, PlayerViewPython
from l3s6.projet.star.interaction.view import PlayerView
from board_manager import BoardManager
from player import Player

@JImplements(IPythonCallback)
class RobotView:
    def __init__(self, ip_address, port, id):
        self.ip_address = ip_address
        self.port = port
        self.id = id
        self.player = Player("ROBOT", 8)
        self.board_manager = BoardManager()

        self.delegate = PlayerViewPython(ip_address, port, id, self)

    @JOverride
    def updateOnOffer(self, id, player, tile):
        if self.player.get_id() != id:
            return

        move = self.board_manager.get_random_tile_placement(tile)
        if move is None:
            return

        orientation, x, y = move

        if board_manager.should_place_meeple(tile):
            self.delegate.send("PLACES", self.player.get_id(), orientation, x, y)
            return

        meeple_placement = self.board_manager.get_random_meeple_placement(tile, orientation)
        if meeple_placement is None:
            return

        direction, zone_index = meeple_placement
        self.delegate.send("PLACES", self.id, orientation, x, y, direction, zone_index)


    @JOverride
    def updateOnPlace(self, id, player, tile, orientation, x, y):
        if id != "ARB":
            return

        self.board_manager.placeTile(x, y, tile, orientation)


if __name__ == '__main__':
    RobotView("localhost", 3000, "ROBOT");