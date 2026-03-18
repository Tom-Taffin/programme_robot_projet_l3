import jvm
from l3s6.projet.star.game.board import Board
from l3s6.projet.star.game.tile import Tile, TileBuilder

class BoardManager:
    def __init__(self):
        self.board = Board()

    def placeTile(self, x, y, tile, orientation):
        tile = TileBuilder.build(orientation + tile);
        self.board.putTileAt(tile, Coordinates(x, y))