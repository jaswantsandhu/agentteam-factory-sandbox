import unittest

from greet import greet


class TestGreet(unittest.TestCase):
    def test_normal_name(self):
        self.assertEqual(greet('Ada'), 'Hello, Ada!')

    def test_name_with_spaces(self):
        self.assertEqual(greet('Ada Lovelace'), 'Hello, Ada Lovelace!')

    def test_empty_string(self):
        self.assertEqual(greet(''), 'Hello, !')


if __name__ == '__main__':
    unittest.main()
