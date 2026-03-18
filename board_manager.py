import jvm
from l3s6.projet.star.game.board import Board
from l3s6.projet.star.game.tile import Tile, TileBuilder

class BoardManager:
    def __init__(self):
        self.board = Board()

    def place_tile(self, x, y, tile, orientation):
        tile = TileBuilder.build(orientation + tile);
        self.board.putTileAt(tile, Coordinates(x, y))

    def get_random_move(self, tile_string):
        """
        Returns a random possible move with the given tile.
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