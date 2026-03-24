import jvm
from abc import ABC, abstractmethod

from l3s6.projet.star.game.tile import Direction
from l3s6.projet.star.game.tile import Tile, TileBuilder

class MoveStrategy(ABC):
    def __init__(self, board):
        self.board = board
        self.player = None
        self.players = {}

    def should_place_meeple(self, tile_string):
        """
        Returns True if the robot should place a meeple with the tile.
        """
        return self.player.hasMeeples()

    @abstractmethod
    def get_tile_placement(self, tile_string):
        """
        Returns a valid move for this tile, or None if there are no valid moves.
        """
        return None

    @abstractmethod
    def get_meeple_placement(self, tile_string):
        """
        Returns a valid move for this tile and a meeple, or None if there are no valid moves.
        """
        return None

    def valid_tile_placements(self, tile_string):
        orientations = ["N", "E", "S", "W"]

        frontier = self.board.getOutsideFrontierTiles()

        valid_placements = []

        for coord in frontier:
            if self.board.hasTile(coord):
                continue

            for orientation in orientations:
                try:
                    tile = TileBuilder().build(orientation + tile_string)
                    x = coord.getX()
                    y = coord.getY()

                    compatible = True
                    for direction in Direction.values():
                        adjacent_coord = coord.getAdjacent(direction)
                        if self.board.hasTile(adjacent_coord):
                            adjacent_tile = self.board.getTileAt(adjacent_coord)
                            if not tile.isCompatibleWith(adjacent_tile, direction):
                                compatible = False
                                break

                    if compatible:
                        valid_placements.append((orientation, x, y))

                except Exception:
                    continue

        return valid_placements