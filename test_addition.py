import unittest
from main import add

class TestAddition(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
    unittest.main()