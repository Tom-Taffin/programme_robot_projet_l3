import jpype
import jpype.imports

if not jpype.isJVMStarted():
    jpype.startJVM(classpath=[
        "./dependencies/PlayerView.jar",
        "./dependencies/game-elements-1.0-SNAPSHOT-jar-with-dependencies.jar",
        "./target/",
    ])