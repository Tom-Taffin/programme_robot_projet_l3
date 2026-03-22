import jvm
import jpype
import unittest

from game_manager import GameManager
from player import Player

from l3s6.projet.star.game.tile import TileBuilder
from l3s6.projet.star.game.tile import Direction
from l3s6.projet.star.game.tile import Orientation
from l3s6.projet.star.game.board import Coordinates


class GameManagerTest(unittest.TestCase):
    def test_place_tile(self):
        player = Player("Robot", 8)
        game_manager = GameManager(player)
        tile_string = "f0-f0-f0-f0"
        game_manager.save_last_drawn_tile(tile_string)
        game_manager.place_tile("E", 0, -1)

        coord = Coordinates(0, -1)
        tile = game_manager.board.getTileAt(coord)

        self.assertEqual(tile, game_manager.board.getTileAt(coord))
        self.assertEqual(Orientation.EAST, game_manager.board.getTileAt(coord).getOrientation())

if __name__ == '__main__':
    unittest.main()
