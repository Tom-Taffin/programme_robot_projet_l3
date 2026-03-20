# Programme Robot

Le programme robot constitue une base pour développer un programme robot qui peut jouer à Carcassonne.
Ce programme agit comme un joueur humain: quand il reçoit une tuile, il doit décider de la position où la poser, et s'il veut y placer un meeple.

## Installation

```bash
Mettre commandes ici
```

## Fonctionnement général

Le programme robot communique avec les autres joueurs via la classe **RobotView**.

L'état du jeu est gardée en mémoire dans **GameManager**.

Les coups sont décidés dans les sous-classes de **MoveStrategy**.

A la réception d'une commande *OFFERS* qui lui est destinée, le robot va donner la tuile reçu à **GameManager**. **GameManager** va a son tour donner la tuile à son attribut **MoveStrategy** via les méthodes *should_place_meeple(tile_string, player)*, *get_tile_placement(tile_string, player)* et *get_meeple_placement(tile_string, player)* pour obtenir un coup. Ce coup est ensuite envoyé à l'arbitre avec la commande *PLACES* dans **RobotView**.

On a affaire à un *design pattern Strategy*: on peut mettre en place différentes stratégies pour le programme robot pour qu'il joue selon différentes tactiques. Pour mettre en place une nouvelle stratégie, il faut créer une sous-classe de **MoveStrategy** et implémenter les 3 méthodes susmentionnées selon la stratégie voulue. Il faut également mettre à jour la stratégie utilisée dans les attributs de **GameManager**.

La stratégie mise en place ici est **RandomMoveStrategy**: chaque coup est choisi aléatoirement parmi ceux disponibles (ce qui n'est pas une bonne stratégie au passage).

## Dépendances

- Game Elements
- Carcassonne Connection Library