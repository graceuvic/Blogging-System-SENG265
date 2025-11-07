
from datetime import datetime
from blogging.post import Post

class Blog:

	#Purpose: initializes a new Blog instance; Args: id(int) - unique identifier for the blog, name(str) - name of the blog, url(str) - web address of the blog, email(str) - email of the blog owner; Returns: None
	def __init__(self, i, n, u, e):
		self.id = i #unique blog ID
		self.name = n #name of the blog
		self.url = u #blog URL
		self.email = e #users email
		self.posts = {} #dictionary to store posts (key: code, value: Post object)
		self.post_count = 0

	#Purpose: checks equality between two blog instances; Args: other(Blog) - another Blog object; Returns: bool - True if both have same id, name, url, and email, false otherwise
	def __eq__(self, other):
		if not isinstance(other, type(self)):
			return False
		return self.id == other.id and self.name == other.name and self.url == other.url and self.email == other.email

	#Purpose: returns a readable str representing the Blog; Returns: str - formatted
	def __str__(self):

		return f"Blog[{self.id}] '{self.name}'"

	#Purpose: returns same as __str__ for debugging; Returns: str - same formatted str
	def __repr__(self):

		return self.__str__()

	#Returns the post with the given code if it exists in the Blogs posts dictionary.
	# Returns None if there is no post with the given code
	def search_post(self, code):
		if code not in self.posts:
			return None
		else:
			return self.posts.get(code)

	#Creates a Post and stores it in the posts dictionary
	def create_post(self, title, text):
		self.post_count += 1
		#self.posts.update({Blog.post_count : Post(Blog.post_count, title, text)})
		self.posts[self.post_count] = Post(self.post_count, title, text)
		return self.posts.get(self.post_count)

	def get_post(self, code):
		return self.posts.get(code, None)

	#Creates a list of all Posts that contain the given keyword in the title or text, then returns that list.
	def retrieve_posts(self, keyword):
		li = []
		for key in self.posts:
			count = self.posts[key].title.count(keyword) + self.posts[key].text.count(keyword)
			if count > 0:
				li.append(self.posts.get(key))

		return li

	#Updates the title and text of a Post with the given code.
	def update_post(self, code, title = None, text = None):
		if code not in self.posts:
			return None
		elif title is None:
			self.posts[code].update_post(None, text)
			return True
		elif text is None:
			self.posts[code].update_post(title, None)
			return True
		else:
			self.posts[code].update_post(title, text)
			return True

	#Deletes the post with the given code if it exists in the Blog's posts dictionary.
	# return: True if a post is successfully deleted. False otherwise
	def delete_post(self, code):
		if code not in self.posts:
			return False
		else:
			self.posts.pop(code)
			return True

	#Returns a list containing all posts in the Blog.
	def list_posts(self):
		li = []
		for key in self.posts:
			li.append(self.posts.get(key))
		li.sort(key=lambda post : post.code, reverse=True)
		return li