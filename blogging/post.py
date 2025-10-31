class Post:
    def __init__(self, code, title, text, creation, update):
        self.code = code
        self.title = title
        self.text = text
        self.creation = creation
        self.update = update

def __eq__(self, other):

	return isinstance(other, Post) and self.code == other.code and self.title == other.title and self.text == other.text

def __str__(self):

	return f"Post[{self.code]}] '{self.title}'"

def __repr__(self):

	return self.__str__()

def update_post(self, title, text):


def matches(self, query):
