import jvm
import jpype
import unittest

from game_manager import GameManager
from player import Player

from l3s6.projet.star.game.tile import TileBuilder
from l3s6.projet.star.game.tile import Direction
from l3s6.projet.star.game.board import Coordinates


class GameManagerTest(unittest.TestCase):
    def test_place_tile(self):
        player = Player("ROBOT", 7)
        game_manager = GameManager(player)

        tile_string = "f0-f0-f0-f0"

        game_manager.save_last_drawn_tile(tile_string)

        tile = TileBuilder().build("N"+tile_string)

        coord = Coordinates(0, -1)

        for direction in Direction.values():
            adjacent_coord = coord.getAdjacent(direction)
            print(adjacent_coord)
            if game_manager.board.hasTile(adjacent_coord):
                adjacent_tile = game_manager.board.getTileAt(adjacent_coord)
                print(adjacent_tile)
                print(tile.isCompatibleWith(adjacent_tile, direction))


if __name__ == '__main__':
    unittest.main()
