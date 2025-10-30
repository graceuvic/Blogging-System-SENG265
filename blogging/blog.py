class Blog:
    def __init__(self, i, n, u, e):
        self.id = i
        self.name = n
        self.url = u
        self.email = e
        self.posts = {}

    def __eq__(self, other):
        return self.id == other.id and self.name == other.name and self.url == other.url and self.email == other.email