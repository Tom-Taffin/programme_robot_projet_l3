import jvm
import unittest

from player import Player
from random_move_strategy import RandomMoveStrategy
from l3s6.projet.star.game.board import Board
from l3s6.projet.star.game.tile import Direction

class StrategyTest(unittest.TestCase):
    def test_get_random_tile_placement(self):
        board = Board()
        player = Player("Robot", 7)
        strategy = RandomMoveStrategy(board)

        tile = "f0-f0-f0-f0"

        orientation, x, y = strategy.get_tile_placement(tile, player)

        self.assertTrue(orientation in ["N", "E", "S", "W"])

        self.assertEqual(0, x)
        self.assertEqual(-1, y)

    def test_get_random_meeple_placement(self):
        board = Board()
        player = Player("Robot", 7)
        strategy = RandomMoveStrategy(board)

        tile = "f0-f0r1f2-f2-f2r1f0"

        _, _, _, direction, zone_index = strategy.get_meeple_placement(tile, player)

        self.assertEqual(1, zone_index)
        self.assertTrue(direction in [Direction.LEFT, Direction.RIGHT])

    def test_get_random_meeple_placement_when_there_are_no_available_placement_for_meeple(self):
        board = Board()
        player = Player("Robot", 7)
        strategy = RandomMoveStrategy(board)

        tile = "f0-f0-f0-f0"

        move = strategy.get_meeple_placement(tile, player)

        self.assertIsNone(move)

if __name__ == '__main__':
    unittest.main()
