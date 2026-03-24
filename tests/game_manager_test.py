import jvm
import jpype
import unittest

from game_manager import GameManager

from l3s6.projet.star.game.tile import TileBuilder, Direction, Orientation
from l3s6.projet.star.game.board import Coordinates
from l3s6.projet.star.game.player import Player

class GameManagerTest(unittest.TestCase):
    def test_place_tile(self):
        game_manager = GameManager()

        player = Player("Robot", 7)
        game_manager.set_robot_player(player)
        tile_string = "f0-f0-f0-f0"
        game_manager.save_last_drawn_tile(tile_string)
        game_manager.place_tile("E", 0, -1)

        coord = Coordinates(0, -1)
        tile = game_manager.board.getTileAt(coord)

        self.assertEqual(tile, game_manager.board.getTileAt(coord))
        self.assertEqual(Orientation.EAST, game_manager.board.getTileAt(coord).getOrientation())

    def test_place_meeple(self):
        game_manager = GameManager()

        player = Player("Robot", 7)
        game_manager.set_robot_player(player)
        tile_string = "f0-f0r1f2-f2-f2r1f0"
        game_manager.save_last_drawn_tile(tile_string)
        game_manager.place_tile("N", 0, -1)

        game_manager.place_meeple(0, -1, "regular", "L1", player)

        coord = Coordinates(0, -1)

        self.assertIsNotNone(game_manager.board.getTileAt(coord).getMeeple())

if __name__ == '__main__':
    unittest.main()
