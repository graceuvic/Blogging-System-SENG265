import unittest
from blogging.post import Post
from datetime import datetime
import time

class PostTest(unittest.TestCase):

	def test_create_post(self):
		#Create a post, make sure the fields are as expected
		p = Post(1, "Title", "Some text")
		self.assertEqual(p.code, 1)
		self.assertEqual(p.title, "Title")
		self.assertEqual(p.text, "Some text")
		self.assertIsInstance(p.creation, datetime)
		self.assertIsInstance(p.update, datetime)
		self.assertEqual(p.creation, p.update)

	def test_update_post(self):

		#Create a post and update it. Make sure fields match the new data
		p = Post(1, "Title", "Text")
		old_update = p.update
		time.sleep(0.01)
		p.update_post(title = "New Title", text = "New Text")
		self.assertEqual(p.title, "New Title")
		self.assertEqual(p.text, "New Text")
		self.assertNotEqual(p.update, old_update)

	def test_matches(self):

		#Make sure matches method functioning properly
		p = Post(1, "My Title", "Some text")
		self.assertTrue(p.matches("title"))
		self.assertTrue(p.matches("some"))
		self.assertFalse(p.matches("other"))

	def test_equality(self):

		#Make sure equality is checked properly
		p1 = Post(1, "Title", "Text")
		p2 = Post(1, "Title", "Text")
		p3 = Post(2, "Title", "Text")
		self.assertEqual(p1, p2)
		self.assertNotEqual(p1, p3)

	def test_str(self):

		p = Post(42, "Hello World", "Content")
		self.assertEqual(str(p), "Post[42] 'Hello World'")

	def test_repr(self):

		p = Post(42, "Hello World", "Content")
		self.assertEqual(repr(p), "Post[42] 'Hello World'")


if __name__ == '__main__':
	unittest.main()

