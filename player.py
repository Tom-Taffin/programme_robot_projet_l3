import jpype
import jpype.imports
from jpype.types import *

jpype.startJVM(classpath=["../game-elements/target/game-elements-1.0-SNAPSHOT.jar"])

from l3s6.projet.star.game.player import Player

class Player():
    def __init__(self, ID, number_of_meeples):
        self.player = Player(ID, number_of_meeples)

    def increment_meeple_count(self):
        self.player.incrementMeepleCount()

    def decrement_meeple_count(self):
        self.player.decrementMeepleCount()

    def has_meeples(self):
        self.player.hasMeeples()