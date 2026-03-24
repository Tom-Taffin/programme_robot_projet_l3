import jpype
import jpype.imports
import os

if not jpype.isJVMStarted():
    DIR_HOME = os.path.dirname(os.path.abspath(__file__))

    jpype.startJVM(classpath=[
        f'{DIR_HOME}/dependencies/PlayerMain.jar',
        f'{DIR_HOME}/dependencies/game-elements-1.0-SNAPSHOT-jar-with-dependencies.jar',
        f'{DIR_HOME}/target/',
    ])