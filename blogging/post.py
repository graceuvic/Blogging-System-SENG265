
from datetime import datetime

class Post:

	def __init__(self, code, title, text, creation = None, update = None):

		self.code = code
		self.title = title
		self.text = text
		self.creation = creation if creation else datetime.now()
		self.update = update if update else self.creation

	def __eq__(self, other):

		return isinstance(other, Post) and self.code == other.code and self.title == other.title and self.text == other.text

	def __str__(self):

		return f"Post[{self.code}] '{self.title}'"

	def __repr__(self):

		return self.__str__()

	def update_post(self, title = None, text = None):

		if title is not None:
			self.title = title

		if text is not None:
			self.text = text
		self.update = datetime.now()

	def matches(self, query):

		q = query.lower()
		return q in self.title.lower() or q in self.text.lower()
