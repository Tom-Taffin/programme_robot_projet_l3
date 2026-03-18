import jpype
import jpype.imports
from jpype.types import *

jpype.startJVM(classpath=["../game-elements/target/game-elements-1.0-SNAPSHOT.jar",
                          "../game-elements/target/dependency/*"])

from l3s6.projet.star.game.board import Board
from l3s6.projet.star.game.tile import Tile
from l3s6.projet.star.game.tile import TileBuilder

class BoardManager:
    def __init__(self):
        self.board = Board()

    def placeTile(self, x, y, tile, orientation):
        tile = TileBuilder.build(orientation ++ tile);
        self.board.putTileAt(tile, Coordinates(x, y))