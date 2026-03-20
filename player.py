import jvm
from l3s6.projet.star.game.player import Player as JavaPlayer

class Player:
    def __init__(self, ID, number_of_meeples):
        self.player = JavaPlayer(ID, number_of_meeples)

    def increment_meeple_count(self):
        self.player.incrementMeepleCount()

    def decrement_meeple_count(self):
        self.player.decrementMeepleCount()

    def has_meeples(self):
        return self.player.hasMeeples()

    def get_id(self):
        return self.player.getId()