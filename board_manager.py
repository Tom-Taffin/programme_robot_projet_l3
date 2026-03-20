import jvm
import random
import jpype
from l3s6.projet.star.game.board import Board
from l3s6.projet.star.game.tile import Tile, TileBuilder

class BoardManager:
    def __init__(self):
        self.board = Board()

    def place_tile(self, x, y, tile, orientation):
        tile = TileBuilder.build(orientation + tile);
        self.board.putTileAt(tile, Coordinates(x, y))

    def should_place_meeple(self, tile_string):
        """
        Returns True if the robot should place a meeple with the tile.
        """
        return random.random() < 0.5

    def get_random_tile_placement(self, tile_string):
        """
        Returns a random possible move with the given tile, or None if there are no valid moves.
        """
        orientations = ["N", "E", "S", "W"]
        frontier = self.board.getOutsideFrontierTiles()

        valid_moves = []

        for coord in frontier:
            for orientation in orientations:
                try:
                    tile = TileBuilder().build(orientation + tile_string)
                    x = coord.getX()
                    y = coord.getY()

                    compatible = True
                    for direction in jpype.JClass("l3s6.projet.star.game.tile.Direction").values():
                        adjacent_coord = coord.getAdjacent(direction)
                        if self.board.hasTile(adjacent_coord):
                            adjacent_tile = self.board.getTileAt(adjacent_coord)
                            if not tile.isCompatibleWith(adjacent_tile, direction):
                                compatible = False
                                break

                    if compatible:
                        valid_moves.append((orientation, x, y))

                except Exception:
                    continue

        if not valid_moves:
            return None

        return random.choice(valid_moves)

    def get_random_meeple_placement(self, tile_string, orientation):
        """
        Returns a random valid zone to place a meeple on the given tile, or None if there are no valid moves.
        """
        Topology = jpype.JClass("l3s6.projet.star.game.edge.Topology")
        Direction = jpype.JClass("l3s6.projet.star.game.tile.Direction")

        try:
            tile = TileBuilder().build(orientation + tile_string)
        except Exception:
            return None

        valid_placements = []

        for direction in Direction.values():
            edge = tile.getEdge(direction)
            for i in range(edge.getSize()):
                zone = edge.getZoneAt(i)

                if zone.getTopology() == Topology.FIELD or zone.hasMeeple():
                    continue

                has_meeple_nearby = False
                for connected_zone in zone.getAllBoardConnectingZones():
                    if connected_zone.hasMeeple():
                        has_meeple_nearby = True
                        break

                if not has_meeple_nearby and zone.hasAdjacentZone():
                    adjacent_zone = zone.getAdjacentZone()
                    for connected_zone in adjacent_zone.getAllBoardConnectingZones():
                        if connected_zone.hasMeeple():
                            has_meeple_nearby = True
                            break

                if not has_meeple_nearby:
                    valid_placements.append((direction, i))

        if not valid_placements:
            return None

        return random.choice(valid_placements)