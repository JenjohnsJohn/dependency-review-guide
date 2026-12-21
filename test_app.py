import unittest
import app


class Tests(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(app.changes({"a":"1"},{"a":"1"}) == [])
        self.assertTrue(app.changes({"a":"1"},{"b":"2"}) == [("a","removed"),("b","added")])
        self.assertTrue(app.changes({"a":"1"},{"a":"2"}) == [("a","changed")])
