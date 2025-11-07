from blogging.blog import Blog
from blogging.post import Post

class Controller:
    def __init__(self):

        self.dict = {"user": "blogging2025"}
        self.blogs = {}
        self.logged_in = False
        self.current = None

#        self.next_post_id = 1

    #Sets the controller's logged_in variable to True if the user inputs the correct username and password.
    # u: the username
    # p: the password
    # return: False if already logged in or if username or password is incorrect. True otherwise.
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

    #Sets logged_out to False if it is not already, and sets the current Blog to None.
    # return: False if already logged out, True otherwise
    def logout(self):
        if(self.logged_in == False):
            return False
        else:
            self.logged_in = False
            self.unset_current_blog()
            return True

    #Creates a Blog and adds it to the controller's blogs dictionary
    # id: The id number of the new Blog
    # name: The name of the new Blog
    # url: the url of the new Blog
    # email: the email connected with the new Blog
    # return: None if logged_in  = False or if id is already in the dictionary, the new Blog otherwise.
    def create_blog(self, id, name, url, email):
        if (self.logged_in == False):
            return None
        elif(id in self.blogs):
            return None
        else:
            self.blogs.update({id : Blog(id, name, url, email)})
            return self.blogs[id]

    #Checks to see if a blog with the specified id is in the controller's blogs dictionary
    # id: The id number of the blog to search for
    # return: None if logged_in = False or if there is no Blog with the specified id. A Blog otherwise.
    def search_blog(self, id):
        if(self.logged_in == False):
            return None
        elif(id not in self.blogs):
            return None
        else:
            return self.blogs.get(id)

    #Creates a list of all blogs that contain the searched name as part of their names
    # name: the name to be searched
    # return: None if logged_in = False, a list containing all blogs with name in their title otherwise
    def retrieve_blogs(self, name):
        if(self.logged_in == False):
            return None
        li = []
        for key in self.blogs:
            count = self.blogs[key].name.count(name)
            if (count > 0):
                li.append(self.blogs[key])

        return li

    #Allows the user to update any information in the blog. If the id is updated, the Blog will be removed
    #from the dictionary and a new, Blog with updated information will replace it.
    # key: the id of the Blog to be updated
    # i: the desired Blog id
    # n: the desired Blog name
    # u: the desired Blog url
    # e: the desired Blog email
    # return: False if logged_in = False or if no blog exists with an id that matches key, True if the Blog updates successfully
    def update_blog(self, key, i, n, u, e):
        if self.logged_in == False:
            return False
        if self.current is not None and self.current.id == key:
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

    #Removes a Blog from the controller's blogs dictionary
    # id: the id of the Blog to be removed
    #return: False if logged_in = False, there are no Blogs in blogs, or there is no blog with the specified id, True otherwise
    def delete_blog(self, id):
        if self.logged_in == False: #Must be logged in to delete a blog.
            return False
        elif self.current is not None and self.current.id == id:
            return False
        elif len(self.blogs) == 0: #Cannot delete a blog when there are none.
            return False
        elif id not in self.blogs:
            return False
        else:
            temp = self.blogs.pop(id)
            return True

     #Creates a list of all Blogs in the controller's blogs dictionary
     # return: a list of all Blogs in the controller
    def list_blogs(self):
        if self.logged_in == False:
            return None
        else:
            li = []
            for key in self.blogs:
                li.append(self.blogs[key])
            return li

     #Sets the current Blog
     # id: the id of the Blog to be set. if no id is entered, the current will be set to None
     # return None if logged_in = False, or if id is not in the blogs dictionrary, True if current is successfully set   
    def set_current_blog(self, id = None):
        if self.logged_in == False:
            return None
        elif id not in self.blogs and id != None:
            return None
        elif id == None:
            self.unset_current_blog()
            return True
        else:
            self.current = self.blogs.get(id)
            return True

     #Returns the current Blog
    def get_current_blog(self):
        return self.current

     #Sets the current Blog to None
    def unset_current_blog(self):
        self.current = None
        return True

    #Creates a new post in the current Blog by calling the Blog's create_post() method
    # return: None if logged out or if there is no current Blog, True if post is successfully created
    def create_post(self, title, text):
        if self.logged_in == False:
            return None
        elif self.current == None:
            return None
        else:
            return self.current.create_post(title, text)

    def search_post(self, id):
        if self.logged_in == False or self.current == None:
            return None
        else:
            return self.current.search_post(id)

     #Calls the current Blog's retrieve_posts() method and returns the list.
     # return:None if not logged in or no current Blog, a list of all posts in the current blog that contain the given keyword
    def retrieve_posts(self, keyword):
        if self.logged_in == False:
            return None
        elif self.current == None:
            return None
        else:
            li = self.current.retrieve_posts(keyword)
            return li

    #Call the current Blog's update_post()
    def update_post(self, code, title = None, text = None):
        if not self.logged_in or self.current is None:
            return None
        return self.current.update_post(code, title, text)

    #Call the current Blog's delete_post()
    def delete_post(self, code):
        if not self.logged_in or self.current is None:
            return None
        return self.current.delete_post(code)

    #Call current Blog's list_posts()
    def list_posts(self):
        if not self.logged_in or self.current is None:
            return None
        return self.current.list_posts()
