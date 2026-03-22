import jvm
import random
import jpype
from move_strategy import MoveStrategy

from l3s6.projet.star.game.tile import TileBuilder
from l3s6.projet.star.game.tile import Direction
from l3s6.projet.star.game.edge import Topology

class RandomMoveStrategy(MoveStrategy):
    def should_place_meeple(self, tile_string, player):
        """
        Returns True if the robot should place a meeple with the tile.
        """
        nbFields = 0

        tile = TileBuilder().build("N" + tile_string)

        for direction in Direction.values():
            edge = tile.getEdge(direction)
            if edge.getSize() == 1 and edge.getZoneAt(0).getTopology() == Topology.FIELD:
                nbFields += 1

        return nbFields < 4 and random.random() < 0.5 and super().should_place_meeple(tile_string, player)

    def get_tile_placement(self, tile_string, player):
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
                    for direction in Direction.values():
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

    def get_meeple_placement(self, tile_string, player):
        """
        Returns a random valid zone to place a meeple on the given tile, or None if there are no valid moves.
        """

        placement = self.get_tile_placement(tile_string, player)
        if placement is None:
            return None

        orientation, x, y = placement

        try:
            tile = TileBuilder().build(orientation + tile_string)
        except:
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

        direction, zone_index = random.choice(valid_placements)
        return (orientation, x, y, direction, zone_index)