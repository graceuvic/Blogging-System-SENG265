from blogging.blog import Blog

class Controller:
    def __init__(self):

        self.dict = {"user": "blogging2025"}
        self.blogs = {}
        self.logged_in = False   
    
    def login(self,u, p):
        if(self.logged_in == True): #Already logged in
            return False
        elif(u not in self.dict): #User not found
            return False
        elif(self.dict[u] == p): #Correct user and password
            self.logged_in = True
            return True
        else:
            return False

    def logout(self):
        if(self.logged_in == False):
            return False
        else:
            self.logged_in = False
            return True
    
    def create_blog(self, id, name, url, email):
        if (self.logged_in == False):
            return None
        elif(id in self.blogs):
            return None
        else:
            self.blogs.update({id : Blog(id, name, url, email)})
            return self.blogs[id]
        
    def search_blog(self, id):
        if(self.logged_in == False):
            return None
        elif(id not in self.blogs):
            return None
        else:
            return self.blogs.get(id)
        
    def retrieve_blogs(self, name):
        if(self.logged_in == False):
            return None
        li = []
        for key in self.blogs:            
            count = self.blogs[key].name.count(name)            
            if (count > 0):
                li.append(self.blogs[key])
        
        return li

    def update_blog(self, key, i, n, u, e):
        if self.logged_in == False:
            return False
        if key != i and i in self.blogs:
            return False
        
        temp = self.search_blog(key)

        if temp:
            if key != i: #if the ID is changed, the blog must be removed and re-added to the dictionary
                temp = self.blogs.pop(key)
                self.create_blog(i, n, u, e)
                return True
            else:
                temp.name = n
                temp.url = u
                temp.email = e
                return True
        else:
            return False

    def delete_blog(self, id):
        if self.logged_in == False: #Must be logged in to delete a blog.
            return False
        elif len(self.blogs) == 0: #Cannot delete a blog when there are none.
            return False
        elif id not in self.blogs:
            return False
        else:
            temp = self.blogs.pop(id)
            return True
        
    def list_blogs(self):
        if self.logged_in == False:
            return None
        else:        
            li = []
            for key in self.blogs:
                li.append(self.blogs[key])        
            return li