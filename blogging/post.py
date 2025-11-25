
from datetime import datetime

class Post:

	#Purpose: initializes a new Post instance; Parameters: code(int) - unique identifier for the post, title(str) - title of the post, text(str) - content of the post, creation - creation timestamp (should default to current time), update - update timestamp (should default to creation time); Returns: None
	def __init__(self, code, title, text, creation_time = None, update_time = None):

		self.code = code #assign unique code to the post

		self.title = title #set the posts title

		self.text = text #set the posts content

		now = datetime.now() #get current time

		self.creation_time = creation_time if creation_time else now #if creation time given, use, otherwise use current time

		self.update_time = update_time if update_time else self.creation_time #if update time given, use, otherwise set to creation time


	#Purpose: checks equality between this post and another post; Parameters: other(Post) - another post instance to compare; Returns: bool - true if same code, title, and text, false otherwise
	def __eq__(self, other):
		#ensure 'other' is a Post and compare
		return isinstance(other, Post) and self.code == other.code and self.title == other.title and self.text == other.text


	#Purpose: returns a readable str that represents the post; Returns: str - str in the format "Post[code] 'title'"
	def __str__(self):

		return f"Post[{self.code}] '{self.title}'"


	#Purpose: returns a representation of the post for debugging; Returns: str - same as __str__ output
	def __repr__(self):

		return f"Post(code = {self.code}, title = {self.title!r}, text = {self.text!r}, creation = {self.creation!r}, update = {self.update!r})"


	#Purpose: updates title and/or text of post, also refreshes the update timestamp; Parameters: title(str) - new title for the post, if none the title does not change, text(str) - new text for the post, if none the text does not change; Returns: None
	def update_post(self, title = None, text = None):

		#update title if new one is provided
		if title is not None:

			self.title = title
		#update text if new content is provided
		if text is not None:

			self.text = text
		#update the timestamp to current time when changes occur
		self.update = datetime.now()


	#Purpose: checks whether the given query str is in the post title or text; Parameters: query(str) - search str to check the title and text; Returns: bool - true if query is found in title or text, false otherwise
	def matches(self, query):

		q = query.lower() #convert query to lowercase (compare is case sensitive)

		return q in self.title.lower() or q in self.text.lower() #return true if query appears

