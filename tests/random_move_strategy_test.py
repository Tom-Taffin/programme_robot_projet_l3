import jvm
import unittest

from l3s6.projet.star.game.player import Player
from random_move_strategy import RandomMoveStrategy
from l3s6.projet.star.game.board import Board
from l3s6.projet.star.game.tile import Direction

class StrategyTest(unittest.TestCase):
    def test_cannot_place_meeple_because_player_doesnt_have_any_meeple(self):
        board = Board()
        player = Player("Robot", 0)
        strategy = RandomMoveStrategy(board)
        strategy.player = player

        tile = "c1-f0-f0-f0"

        res = strategy.should_place_meeple(tile)

        self.assertFalse(res)

    def test_cannot_place_meeple_because_tile_is_all_fields(self):
        board = Board()
        player = Player("Robot", 7)
        strategy = RandomMoveStrategy(board)
        strategy.player = player

        tile = "f0-f0-f0-f0"

        res = strategy.should_place_meeple(tile)

        self.assertFalse(res)

    def test_get_random_tile_placement(self):
        board = Board()
        player = Player("Robot", 7)
        strategy = RandomMoveStrategy(board)
        strategy.player = player

        tile = "f0-f0-f0-f0"

        orientation, x, y = strategy.get_tile_placement(tile)

        self.assertTrue(orientation in ["N", "E", "S", "W"])

        self.assertEqual(0, x)
        self.assertEqual(-1, y)

    def test_get_random_meeple_placement_road(self):
        board = Board()
        player = Player("Robot", 7)
        strategy = RandomMoveStrategy(board)
        strategy.player = player

        tile = "f0r1f2-f2-f2r1f0-f0"

        _, _, _, direction, zone_index = strategy.get_meeple_placement(tile)

        self.assertEqual(1, zone_index)
        self.assertTrue(direction in [Direction.LEFT, Direction.RIGHT])

    def test_get_random_meeple_placement_city(self):
            board = Board()
            player = Player("Robot", 7)
            strategy = RandomMoveStrategy(board)
            strategy.player = player

            tile = "c0-f1-f1-c0"

            _, _, _, direction, zone_index = strategy.get_meeple_placement(tile)

            self.assertEqual(0, zone_index)

    def test_get_random_meeple_placement_when_there_are_no_available_placement_for_meeple(self):
        board = Board()
        player = Player("Robot", 7)
        strategy = RandomMoveStrategy(board)
        strategy.player = player

        tile = "f0-f0-f0-f0"

        move = strategy.get_meeple_placement(tile)

        self.assertIsNone(move)

if __name__ == '__main__':
    unittest.main()
