
from datetime import datetime
from blogging.post import Post

class Blog:
    def __init__(self, i, n, u, e):
        self.id = i
        self.name = n
        self.url = u
        self.email = e
        self.posts = {}
	self.next_post_code = 1

    def __eq__(self, other):
        return self.id == other.id and self.name == other.name and self.url == other.url and self.email == other.email

	def __str__(self):



	def __repr__(self):



	def create_post(self, title, text):



	def get_post(self, code):



	def retrieve_posts(self, keyword):



	def update_post(self, code, title = None, text = None):



	def delete_post(self, code):



	def list_posts(self):
