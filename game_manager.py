import jvm
import jpype
from l3s6.projet.star.game.board import Board, Coordinates
from l3s6.projet.star.game.meeple import Meeple
from l3s6.projet.star.game.tile import Tile, TileBuilder, Direction
from java.lang import Character

from random_move_strategy import RandomMoveStrategy

class GameManager:
    def __init__(self):
        self.board = Board()
        self.robot_player = None
        self.move_strategy = RandomMoveStrategy(self.board)
        self.last_drawn_tile = None
        self.players = {}

    def set_robot_player(self, player):
        self.robot_player = player
        self.move_strategy.player = player
        self.players[self.robot_player.getID()] = player

    def add_other_player(self, player):
        self.players[player.getID()] = player
        self.move_strategy.players[player.getID()] = player

    def collect_meeple(self, player, meeple_type, x, y):
        coord = Coordinates(int(x), int(y))

        if not self.board.hasTile(coord):
            return

        tile = self.board.getTileAt(coord)

        for direction in Direction.values():
            edge = tile.getEdge(direction)
            for i in range(edge.getSize()):
                zone = edge.getZoneAt(i)
                if zone.hasMeeple():
                    meeple = zone.getMeeple()
                    if str(meeple.getPlayer().getID()) == player:
                        zone.giveBackMeeple()
                        return

    def save_last_drawn_tile(self, tile):
        self.last_drawn_tile = tile

    def place_tile(self, orientation, x, y):
        tileBuilder = TileBuilder()

        try:
            tile = tileBuilder.build(orientation + self.last_drawn_tile)
        except:
            return

        self.board.putTileAt(tile, Coordinates(x, y))

    def place_meeple(self, x, y, type, position, player):
        coordinates = Coordinates(x, y)
        tile = self.board.getTileAt(coordinates)

        try:
            player = self.players[player.getID()]

            if position == "A":
                tile.setAbbeyMeeple(Meeple(player, coordinates))
                return

            index = int(position[1:])
            zone = tile.getZoneAt(Direction.fromChar(Character(position[0])), index)

            zone.setMeeple(Meeple(player, coordinates))

            player.decrementMeepleCount()

        except Exception as e:
            return


    def should_place_meeple(self, tile_string):
        """
        Returns True if the robot should place a meeple with the tile.
        """
        return self.move_strategy.should_place_meeple(str(tile_string))

    def get_tile_placement(self, tile_string):
        """
        Returns a random possible move with the given tile, or None if there are no valid moves.
        """
        return self.move_strategy.get_tile_placement(str(tile_string))

    def get_meeple_placement(self, tile_string):
        """
        Returns a random valid zone to place a meeple on the given tile, or None if there are no valid moves.
        """
        return self.move_strategy.get_meeple_placement(str(tile_string))