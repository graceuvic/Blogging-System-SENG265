from blogging.controller import Controller

class Blog(Controller):
    def __init__(self, i, n, u, e):
        self.id = i
        self.name = n
        self.url = u
        self.email = e
        self.posts = {}

