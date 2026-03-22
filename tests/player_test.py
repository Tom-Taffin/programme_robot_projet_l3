import unittest

from player import Player

class PlayerTest(unittest.TestCase):
    def test_creation(self):
        player = Player("Robot", 8)
        self.assertEqual("Robot", player.get_id())


if __name__ == '__main__':
    unittest.main()
