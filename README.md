# Programme Robot - Projet l3

Le programme robot constitue une base pour développer un programme robot qui peut jouer à Carcassonne.
Ce programme agit comme un joueur humain: quand il reçoit une tuile, il doit décider de la position où la poser, et s'il veut y placer un meeple.

## Installation

Installer la librairie *Python* JPype:

```bash
pip install jpype1
```

Récupérer les fichiers présents sur le répertoire git, et lancer les commandes suivantes:

*Linux:*
```bash
javac -cp "dependencies/PlayerMain.jar:dependencies/game-elements-1.0-SNAPSHOT-jar-with-dependencies.jar" \
      --release 11 \
      -d target/ IPythonCallback.java PlayerViewPython.java
```

*Windows:*
```bash
javac -cp "dependencies/PlayerMain.jar;dependencies/game-elements-1.0-SNAPSHOT-jar-with-dependencies.jar" \
      --release 11 \
      -d target/ IPythonCallback.java PlayerViewPython.java \
```

Pour éxecuter le programme robot, il faut lancer la commande:

```bash
python robot_view.py <IPAddress> <Port> <ID>
```

Le programme robot se connectera ainsi au réflecteur et pourra participer à la partie.

## Fonctionnement général

Le programme robot communique avec les autres joueurs via la classe **RobotView**.

L'état du jeu est gardée en mémoire dans **GameManager**.

Les coups sont décidés dans l'attribut **move_strategy** de la classe **GameManager**.

A la réception d'une commande *OFFERS* qui lui est destinée, **RobotView** va donner la tuile reçu à **GameManager**. **GameManager** va a son tour donner la tuile à son attribut **move_strategy** pour obtenir un coup à jouer. Ce coup est ensuite envoyé à l'arbitre avec la commande *PLACES* dans **RobotView**.

## Réflexion sur le prochain coup à jouer

La réflexion quand au prochain coup se déroule en 2 temps.

En premier lieu, **GameManager** demande à la stratégie actuelle s'il vaut mieux jouer une tuile seule, ou avec un meeple. Cela se fait avec la méthode *should_place_meeple* qui renvoie un booléen.

Si la stratégie estime qu'il faut seulement poser une tuile, c'est *get_tile_placement* qui va être appelé. Cette méthode va renvoyer des coordonnées et une orientation.

Si la tactique estime qu'il faut également placer un meeple, *get_meeple_placement* va être appelé. Cette méthode renvoie des coordonnées et une orientation pour la tuile, et une direction et un index pour la position du meeple sur la tuile.

## Mise en place d'une stratégie

On a affaire à un *design pattern Strategy*: on peut mettre en place différentes stratégies pour le programme robot pour qu'il joue selon différentes tactiques.

Pour mettre en place une nouvelle stratégie, il faut créer une sous-classe de **MoveStrategy** et implémenter les méthodes *should_place_meeple*, *get_tile_placement* et *get_meeple_placement* selon la stratégie voulue.

Il faut également mettre à jour l'attribut **move_strategy** de **GameManager**.

La stratégie mise en place actuellement est **RandomMoveStrategy**: chaque coup est choisi aléatoirement parmi ceux valides (ce qui n'est pas une bonne stratégie au passage).

## Implémentation Python

Le programme robot est écrit en *Python*. Ce qui permet d'implémenter des stratégies plus compliquées, notamment à base de recherche du meilleur coup.

Ce choix nous a donc incité à utiliser la librairie **Jpype** afin de traduire les classes *Java* en *Python*.

Cette librairie ne permet cependant pas aux classes *Python* d'hériter de classes abstraites *Java*, elle peut néanmoins étendre des interfaces *Java*. Il a fonc fallu faire 2 classes et 1 interface intermédiaire afin de permettre au programme robot de recevoir les commandes.

**PlayerViewPython.java** est une classe qui hérite de **PlayerView** de la librairie *Carcassonne Connection Library*. Elle possède un attribut de type **IPythonCallback.java** qu'elle appelle dans chaque méthode.

**IPythonCallback.java** est une interface qui définit les méthodes de callback appelées par **PlayerViewPython** : *updateOnOffer*, *updateOnPlace* et *updateOnBlameWithReason*.

Il ne reste qu'à faire une classe Python qui implémente l'interface **IPythonCallback** avec `@JImplements`. C'est le rôle de **PythonCallback** dans le fichier **robot_view.py**, qui reçoit les appels Java et les redirige vers **RobotView**.

## Dépendances

- [Game Elements](https://gitlab-etu.fil.univ-lille.fr/l3s6-projet-g6-star/game-elements) : librairie contenant les classes du jeu Carcassonne
- [Carcassonne Connection Library](https://gitlab-etu.fil.univ-lille.fr/l3s6-projet-g6-star/carcassonne_connection_library) : librairie gérant la communication avec le réflecteur
- **JPype** : librairie Python permettant d'utiliser des classes Java depuis Python
