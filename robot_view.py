import jpype
import jpype.imports
from jpype.types import *

jpype.startJVM(classpath=["../carcassonne_connection_library/target/reflector-interaction-1.0-SNAPSHOT.jar"])

from l3s6.projet.star.interaction.view import PlayerView


class RobotView:
    def __init__(self, ipAddress, port, id):
        self.ipAddress = ipAddress
        self.port = port
        self.id = id
        self.delegate = PlayerView(ipAddress, port, id)