import jpype
import jpype.imports
from jpype.types import *

jpype.startJVM(classpath=["../game-elements/target/game-elements-1.0-SNAPSHOT.jar"])

from l3s6.projet.star.game.board import Board

class BoardManager:
    def __init__(self):
        self.board = Board()