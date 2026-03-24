import jvm
import sys
from jpype import JImplements, JOverride
from l3s6.projet.star.robot import IPythonCallback
from l3s6.projet.star.robot import PlayerViewPython
from l3s6.projet.star.game.player import Player
from l3s6.projet.star.interaction.role import Role

from game_manager import GameManager

@JImplements(IPythonCallback)
class PythonCallback:
    def __init__(self, robot_view):
        self.robot_view = robot_view

    @JOverride
    def updateOnOffer(self, id, player, tile):
        try:
            self.robot_view.updateOnOffer(id, player, tile)
        except Exception as e:
            import traceback
            traceback.print_exc()

    @JOverride
    def updateOnPlace(self, id, player, orientation, x, y):
        try:
            self.robot_view.updateOnPlace(id, player, orientation, x, y)
        except Exception as e:
            import traceback
            traceback.print_exc()

    @JOverride
    def updateOnPlaceWithMeeple(self, id, player, orientation, x, y, meeple_type, meeple_position):
        try:
            self.robot_view.updateOnPlaceWithMeeple(id, player, orientation, x, y, meeple_type, meeple_position)
        except Exception as e:
            import traceback
            traceback.print_exc()

    @JOverride
    def updateOnBlameWithReason(self, id, player, reason):
        try:
            self.robot_view.updateOnBlameWithReason(id, player, reason)
        except Exception as e:
            import traceback
            traceback.print_exc()

    @JOverride
    def updateOnCollectAtStart(self, id, player, meeple_type, nb_meeple):
        try:
            self.robot_view.initialize_players(id, player, meeple_type, nb_meeple)
        except Exception as e:
            import traceback
            traceback.print_exc()

    @JOverride
    def updateOnCollect(self, id, player, meeple_type, x, y):
        try:
            self.robot_view.collect_meeple(id, player, meeple_type, x ,y)
        except Exception as e:
            import traceback
            traceback.print_exc()


class RobotView:
    def __init__(self, ip_address, port, id):
        self.ip_address = ip_address
        self.port = port
        self.id = id
        self.player = None
        self.game_manager = GameManager()

        callback = PythonCallback(self)
        self.delegate = PlayerViewPython(ip_address, port, id, callback)
        self.delegate.send("PLAYS")

    @JOverride
    def initialize_players(self, id, player, meeple_type, nb_meeple):
        if not self.delegate.getRoleManager().isRole(id, Role.REFEREE):
            return

        if player == self.id:
            self.player = Player(self.id, nb_meeple)
            self.game_manager.set_robot_player(self.player)

    @JOverride
    def updateOnOffer(self, id, player, tile):
        if not self.delegate.getRoleManager().isRole(id, Role.REFEREE):
            return

        self.game_manager.save_last_drawn_tile(tile)

        if self.player.getID() != player:
            return
        
        self._play_turn(tile)

    @JOverride
    def updateOnPlace(self, id, player, orientation, x, y):
        if not self.delegate.getRoleManager().isRole(id, Role.REFEREE):
            return

        self.game_manager.place_tile(orientation, x, y)

    @JOverride
    def updateOnPlaceWithMeeple(self, id, player, orientation, x, y, meeple_type, meeple_position):
        if not self.delegate.getRoleManager().isRole(id, Role.REFEREE):
            return

        self.game_manager.place_tile(orientation, x, y)

        if player != self.player.getID():
            self.game_manager.place_meeple(x, y, meeple_type, meeple_position, Player(player, 10))
        else:
            self.player.decrementMeepleCount()
            self.game_manager.place_meeple(x, y, meeple_type, meeple_position, self.player)


    def collect_meeple(self, id, player, meeple_type, x, y):
        if not self.delegate.getRoleManager().isRole(id, Role.REFEREE):
            return

        self.game_manager.collect_meeple(player, meeple_type, x, y)


    def updateOnBlameWithReason(self, id, player, reason):
        if not self.delegate.getRoleManager().isRole(id, Role.REFEREE):
            return

        if player != self.player.getID():
            return

        tile = self.game_manager.last_drawn_tile

        self._play_turn(tile)

    def _play_turn(self, tile):
        if self.game_manager.should_place_meeple(tile):
            move = self.game_manager.get_meeple_placement(tile)

            if move is None:
                return

            orientation, x, y, direction, zone_index = move
            self.delegate.send("PLACES", self.id, orientation, x, y, "regular", str(direction)[0] + str(zone_index))
        else:
            move = self.game_manager.get_tile_placement(tile)

            if move is None:
                return

            orientation, x, y = move
            self.delegate.send("PLACES", self.player.getID(), orientation, x, y)

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print("Usage: python robot_view.py <ipAddress> <port> <id>")
        sys.exit(1)

    ipAddress = sys.argv[1]
    port = int(sys.argv[2])
    id_robot = sys.argv[3]

    robot = RobotView(ipAddress, port, id_robot)

    while True:
        pass