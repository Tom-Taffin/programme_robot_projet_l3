import jpype
import jpype.imports
from jpype.types import *

jpype.startJVM(classpath=["../game-elements/target/game-elements-1.0-SNAPSHOT.jar"])

from l3s6.projet.star.game.board import Board
from l3s6.projet.star.game.board import Tile
from l3s6.projet.star.game.board import TileBuilder
from l3s6.projet.star.game.board import Coordinates

class BoardManager:
    def __init__(self):
        self.board = Board()

    def placeTile(self, x, y, tile, orientation):
        tile = TileBuilder.build(orientation ++ tile);
        self.board.putTileAt(tile, Coordinates(x, y))