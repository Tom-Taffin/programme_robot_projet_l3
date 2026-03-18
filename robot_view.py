import jvm
from jpype import JImplements, JOverride
from l3s6.projet.star.robot import IPythonCallback, PlayerViewPython
from l3s6.projet.star.interaction.view import PlayerView
from board_manager import BoardManager

@JImplements(IPythonCallback)
class RobotView:
    def __init__(self, ip_adress, port, id):
        self.ip_adress = ip_adress
        self.port = port
        self.id = id
        self.board_manager = BoardManager()

        self.delegate = PlayerViewPython(ipAddress, port, id, self)

    @JOverride
    def updateOnOffer(self, id, player, tile):
        if self.id != id:
            return

    @JOverride
    def updateOnPlace(self, id, player, tile, orientation, x, y):
        if id != "ARB":
            return

        self.board_manager.placeTile(x, y, tile, orientation)
