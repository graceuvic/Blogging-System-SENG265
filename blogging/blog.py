
from datetime import datetime
from blogging.post import Post
from blogging.dao.post_dao_pickle import PostDAOPickle

class Blog:

	#Purpose: initializes a new Blog instance; Parameters: id(int) - unique identifier for the blog, name(str) - name of the blog, url(str) - web address of the blog, email(str) - email of the blog owner; Returns: None
	def __init__(self, i, n, u, e):

		self.id = i #unique blog ID
		self.name = n #name of the blog
		self.url = u #blog URL
		self.email = e #users email
#		self.posts = {} #dictionary to store posts (key: code, value: Post object)
		self.posts = PostDAOPickle(self)
		self.post_count = 0


	#Purpose: checks equality between two blog instances; Parameters: other(Blog) - another Blog object; Returns: bool - True if both have same id, name, url, and email, false otherwise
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


	#Purpose: search for a post in the blog by its unique code; Parameters: code - represents the unique identifier of the post; Returns: the Post object if found, otherwise returns None
	def search_post(self, code):

		return self.posts.search_post(code)

	#Purpose: create a new post in the blog with a unique code and store it in the posts dictionary; Parameters: title - str representing title of post, text - str representing content of post; Returns: return new Post object
	def create_post(self, title, text):

		self.post_count += 1 #increment the post_count to gen a code for the new post

		post = Post(self.post_count, title, text)

		return self.posts.create_post(post)

	#Purpose: retrieve a post from the blog by its unique code; Parameters: code - int representing unique code of post; Returns: Post object if it exists, otherwise returns None
	def get_post(self, code):

		return self.posts.get(code, None) #use the dictionary get method to return the post if it exists

	#Purpose: retrieve all posts with title or text containing given keyword; Parameters: keyword - str representing the word or phrase to search for in posts; Returns: a list of Post objects containing keyword in title or text
	def retrieve_posts(self, keyword):

		return self.posts.retrieve_posts(keyword)

	#Purpose: update title and/or text of an existing post using its code; Parameters: code - int representing unique identifier of post to update, title - str representing new post title, text - str representing new post text; Returns: bool, True if post was updated, None if no post exists
	def update_post(self, code, title = None, text = None):

		return self.posts.update_post(code, title, text)

	#Purpose: delete a post from the blog using its code; Parameters: code - int representing unique identifier of the post to delete; Returns: True - if post exists and was successfully deleted, False - if no post exists with the given code
	def delete_post(self, code):

		return self.posts.delete_post(code)



	def reset_persistence(self):
		# Recreate the PostDAOPickle instance, copying existing posts
		old_posts = self.posts.posts  # grab existing posts

		old_next_code = self.post_count

		self.posts = PostDAOPickle(self)

		self.posts.posts = old_posts   # restore the posts

		self.post_count = old_next_code


	#Purpose: return all posts in the blog as a list, sorted by code in descending order; Returns: a list of Post objects sorted by code, newest code to oldest
	def list_posts(self):

		return self.posts.list_posts()
