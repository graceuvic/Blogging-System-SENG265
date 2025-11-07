
from datetime import datetime
from blogging.post import Post

class Blog:

	#Purpose: initializes a new Blog instance; Parameters: id(int) - unique identifier for the blog, name(str) - name of the blog, url(str) - web address of the blog, email(str) - email of the blog owner; Returns: None
	def __init__(self, i, n, u, e):

		self.id = i #unique blog ID
		self.name = n #name of the blog
		self.url = u #blog URL
		self.email = e #users email
		self.posts = {} #dictionary to store posts (key: code, value: Post object)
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

		if code not in self.posts:
			#if code is not a key in posts dictionary, return None
			return None
		else:
			#if code exists, retrieve and return Post object from the dictionary
			return self.posts.get(code)


	#Purpose: create a new post in the blog with a unique code and store it in the posts dictionary; Parameters: title - str representing title of post, text - str representing content of post; Returns: return new Post object
	def create_post(self, title, text):

		self.post_count += 1 #increment the post_count to gen a code for the new post

		self.posts[self.post_count] = Post(self.post_count, title, text) #create a new Post object and store it in dictionary with the code as key

		return self.posts.get(self.post_count) #return newly created Post object


	#Purpose: retrieve a post from the blog by its unique code; Parameters: code - int representing unique code of post; Returns: Post object if it exists, otherwise returns None
	def get_post(self, code):

		return self.posts.get(code, None) #use the dictionary get method to return the post if it exists


	#Purpose: retrieve all posts with title or text containing given keyword; Parameters: keyword - str representing the word or phrase to search for in posts; Returns: a list of Post objects containing keyword in title or text
	def retrieve_posts(self, keyword):

		li = [] #initialize an empty list to store matching posts

		for key in self.posts: #iter over all posts in the dictionary
			#count times keyword is in both the title and text
			count = self.posts[key].title.count(keyword) + self.posts[key].text.count(keyword)

			if count > 0: #if keyword appears at least once, add post to list

				li.append(self.posts.get(key))

		return li


	#Purpose: update title and/or text of an existing post using its code; Parameters: code - int representing unique identifier of post to update, title - str representing new post title, text - str representing new post text; Returns: bool, True if post was updated, None if no post exists
	def update_post(self, code, title = None, text = None):

		if code not in self.posts: #check if post with given code exists

			return None
		#if only text is given, update only text
		elif title is None:

			self.posts[code].update_post(None, text) #calls Post method to update

			return True
		#if only title is given, update only title
		elif text is None:

			self.posts[code].update_post(title, None) #calls Post method to update

			return True
		#if both title and text are given, update both
		else:

			self.posts[code].update_post(title, text) #calls Post method to update

			return True


	#Purpose: delete a post from the blog using its code; Parameters: code - int representing unique identifier of the post to delete; Returns: True - if post exists and was successfully deleted, False - if no post exists with the given code
	def delete_post(self, code):
		#check if the post exists
		if code not in self.posts:

			return False
		else:
			#remove the post from the dictionary
			self.posts.pop(code) #pop removes the key-value from the dictionary

			return True


	#Purpose: return all posts in the blog as a list, sorted by code in descending order; Returns: a list of Post objects sorted by code, newest code to oldest
	def list_posts(self):

		li = []
		#collect all posts from dictionary
		for key in self.posts:

			li.append(self.posts.get(key)) #get the Post object for current key
		#sort list by post code in descending order
		li.sort(key = lambda post : post.code, reverse = True) #reverse = True makes highest code first

		return li
