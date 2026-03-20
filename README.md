# Programme Robot

Le programme robot constitue une base pour développer un programme robot qui peut jouer à Carcassonne.
Ce programme agit comme un joueur humain: quand il reçoit une tuile, il doit décider de la position où la poser, et s'il veut y placer un meeple.

## Installation

```bash

```

## Fonctionnement général

Le programme robot communique avec les autres joueurs via la classe **RobotView**.

L'état du jeu est gardée en mémoire dans **GameManager**.

Les coups sont décidés dans la classe **MoveManager** et ses enfants.

A la réception d'une commande *OFFERS* qui lui est destinée, le robot va donner la tuile reçu à **GameManager**. **GameManager** va a son tour donner la tuile à son attribut **MoveManager** via les méthodes *should_place_meeple(tile_string, player)*, *get_tile_placement(tile_string, player)* et *get_meeple_placement(tile_string, orientation, player)*.