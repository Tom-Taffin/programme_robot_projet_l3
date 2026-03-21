from abc import ABC, abstractmethod
class MoveStrategy(ABC):
    def __init__(self, board):
        self.board = board

    def should_place_meeple(self, tile_string, player):
        """
        Returns True if the robot should place a meeple with the tile.
        """
        return player.has_meeples()

    @abstractmethod
    def get_tile_placement(self, tile_string, player):
        """
        Returns a valid move for this tile, or None if there are no valid moves.
        """
        return None

    @abstractmethod
    def get_meeple_placement(self, tile_string, player):
        """
        Returns a valid move for this tile and a meeple, or None if there are no valid moves.
        """
        return None