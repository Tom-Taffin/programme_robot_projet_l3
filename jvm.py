import jpype
import jpype.imports

if not jpype.isJVMStarted():
    jpype.startJVM(classpath=[
        "./target/PlayerView.jar",
        "./target/reflector-interaction-1.0-SNAPSHOT.jar",
        "./target/game-elements-1.0-SNAPSHOT-jar-with-dependencies.jar",
        "./target/",
    ])