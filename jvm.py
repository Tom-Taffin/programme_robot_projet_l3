import jpype
import jpype.imports

if not jpype.isJVMStarted():
    jpype.startJVM(classpath=[
        "../carcassonne_connection_library/target/AdminView.jar",
        "../carcassonne_connection_library/target/PlayerView.jar",
        "../carcassonne_connection_library/target/reflector-interaction-1.0-SNAPSHOT.jar",
        "../game-elements/target/game-elements-1.0-SNAPSHOT-jar-with-dependencies.jar",
        "./target/",
    ])