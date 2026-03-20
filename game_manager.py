import jvm
import random
import jpype
from l3s6.projet.star.game.board import Board
from l3s6.projet.star.game.tile import Tile, TileBuilder
from random_move_manager import RandomMoveManager


class GameManager:
    def __init__(self, player):
        self.board = Board()
        self.player = player
        self.move_manager = RandomMoveManager(self.board)

    def place_tile(self, x, y, tile, orientation):
        tile = TileBuilder.build(orientation + tile);
        self.board.putTileAt(tile, Coordinates(x, y))

    def should_place_meeple(self, tile_string):
        """
        Returns True if the robot should place a meeple with the tile.
        """
        return self.move_manager.should_place_meeple(tile_string, self.player)

    def get_tile_placement(self, tile_string):
        """
        Returns a random possible move with the given tile, or None if there are no valid moves.
        """
        return self.move_manager.get_tile_placement(tile_string)

    def get_meeple_placement(self, tile_string, orientation, self.player):
        """
        Returns a random valid zone to place a meeple on the given tile, or None if there are no valid moves.
        """
        return self.move_manager.get_meeple_placement(tile_string, self.player)