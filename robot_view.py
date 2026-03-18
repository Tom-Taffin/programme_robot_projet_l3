import jvm
from jpype import JImplements, JOverride
from l3s6.projet.star.robot import IPythonCallback, PlayerViewPython
from l3s6.projet.star.interaction.view import PlayerView
from board_manager import BoardManager
from player import Player



@JImplements(IPythonCallback)
class RobotView:
    def __init__(self, ip_adress, port, id):
        self.ip_adress = ip_adress
        self.port = port
        self.id = id
        self.player = Player("ROBOT", 8)
        self.board_manager = BoardManager()

        self.delegate = PlayerViewPython(ipAddress, port, id, self)

    @JOverride
    def updateOnOffer(self, id, player, tile):
        if self.id != id:
            return

        move = self.board_manager.getRandomMove(tile)

        if move is None:
            return
        orientation, x, y = move

        self.delegate.send("PLACES", self.player.get_id(), orientation, x, y)

    @JOverride
    def updateOnPlace(self, id, player, tile, orientation, x, y):
        if id != "ARB":
            return

        self.board_manager.placeTile(x, y, tile, orientation)
