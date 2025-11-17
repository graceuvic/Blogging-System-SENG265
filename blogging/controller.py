from blogging.blog import Blog
from blogging.post import Post
from blogging.dao.blog_dao_json import BlogDAOJSON
from blogging.exception.invalid_logout_exception import InvalidLogoutException
from blogging.exception.invalid_login_exception import InvalidLoginException
from blogging.exception.duplicate_login_exception import DuplicateLoginException
from blogging.exception.illegal_access_exception import IllegalAccessException
from blogging.exception.illegal_operation_exception import IllegalOperationException
from blogging.exception.no_current_blog_exception import NoCurrentBlogException

class Controller:

	#Purpose: initializes the Controller object with default values
    def __init__(self):

        self.dict = {"user": "123456", "ali": "@G00dPassw0rd"} #valid username-password pair

        #self.blogs = {} #dictionary to store blogs (key: id, value: Blog object)
        self.blogs = BlogDAOJSON()

        self.logged_in = False #flag for login status

        self.current = None #currently selected blog


    #Purpose: Sets the controller's logged_in variable to True if the user inputs the correct username and password; Parameters: u - the username, p: the password; Returns: False if already logged in or if username or password is incorrect. True otherwise.
    def login(self,u, p):

        if(self.logged_in == True): #Already logged in

            raise DuplicateLoginException()

        elif(u not in self.dict): #User not found

            raise InvalidLoginException()

        elif(self.dict.get(u) != p): #Incorrect password

            raise InvalidLoginException()

        else:
            self.logged_in = True
            return True
            


    #Purpose: Sets logged_out to False if it is not already, and sets the current Blog to None; Returns: False if already logged out, True otherwise
    def logout(self):

        if(self.logged_in == False):

            raise InvalidLogoutException()

        else:

            self.unset_current_blog()

            self.logged_in = False            

            return True


    #Purpose: Creates a Blog and adds it to the controller's blogs dictionary; Parameters: id - The id number of the new Blog, name - The name of the new Blog, url - the url of the new Blog, email - the email connected with the new Blog; Returns: None if logged_in  = False or if id is already in the dictionary, the new Blog otherwise.
    def create_blog(self, id, name, url, email):

        if (self.logged_in == False):

            raise IllegalAccessException #cannot create blog if user is not logged in
        
        else:
            return self.blogs.create_blog(Blog(id, name, url, email))

        # elif(id in self.blogs):

        #     raise IllegalOperationException() #cannot create blog if id already exists

        # else:
		# #create a new Blog object and add it to the blogs dictionary with id as key
        #     self.blogs.update({id : Blog(id, name, url, email)})

        #     return self.blogs[id]


    #Purpose: Checks to see if a blog with the specified id is in the controller's blogs dictionary; Parameters: id -  The id number of the blog to search for; Returns: None if logged_in = False or if there is no Blog with the specified id. A Blog otherwise.
    def search_blog(self, id):

        if(self.logged_in == False):
            raise IllegalAccessException() #cannot search if user is not logged in
        
        else:
            return self.blogs.search_blog(id)

        # elif(id not in self.blogs):

        #     return None #no blog found with given id

        # else:

        #     return self.blogs.get(id)
        


    #Purpose: Creates a list of all blogs that contain the searched name as part of their names; Purpose: name - the name to be searched; Returns: None if logged_in = False, a list containing all blogs with name in their title otherwise
    def retrieve_blogs(self, name):

        if(self.logged_in == False):

            raise IllegalAccessException() #user must be logged in to search blogs
        
        else:
            return self.blogs.retrieve_blogs(name)

        # li = [] #list to store matching blogs

        # for key in self.blogs: #iter through all blogs in dictionary

        #     count = self.blogs[key].name.count(name) #count times of name in blogs name

        #     if (count > 0):

        #         li.append(self.blogs[key]) #add matching blog to list

        # return li


    #Purpose: Allows the user to update any information in the blog. If the id is updated, the Blog will be removed from the dictionary and a new, Blog with updated information will replace it; Parameters: key - the id of the Blog to be updated, i - the desired Blog id, n - the desired Blog name, u - the desired Blog url, e - the desired Blog email; Returns: False if logged_in = False or if no blog exists with an id that matches key, True if the Blog updates successfully
    def update_blog(self, key, i, n, u, e):

        if self.logged_in == False:

            raise IllegalAccessException() #user must be logged in to update a blog

        if self.current is not None and self.current.id == key:

            raise IllegalOperationException() #cannot modify the currently active blog
        
        else:

            return self.blogs.update_blog(key, Blog(i, n, u, e))

        # if key != i and i in self.blogs:

        #     raise IllegalOperationException() #prevent multiple of same id when changing blog id

        # temp = self.search_blog(key) #find the existing blog by id

        # if temp:

        #     if key != i: #if the ID is changed, the blog must be removed and re-added to the dictionary

        #         temp = self.blogs.pop(key)

        #         self.create_blog(i, n, u, e)

        #         return True

        #     else:
		# #update existing blog fields
        #         temp.name = n

        #         temp.url = u

        #         temp.email = e

        #         return True

        # else:

        #     raise IllegalOperationException()


    #Purpose: Removes a Blog from the controller's blogs dictionary; Parameters: id - the id of the Blog to be removed; Returns: False if logged_in = False, there are no Blogs in blogs, or there is no blog with the specified id, True otherwise
    def delete_blog(self, id):

        if self.logged_in == False: #Must be logged in to delete a blog.

            raise IllegalAccessException()

        elif self.current is not None and self.current.id == id: #cannot delete currently active blog

            raise IllegalOperationException()
        
        else:
            return self.blogs.delete_blog(id)

        # elif len(self.blogs) == 0: #Cannot delete a blog when there are none.

        #     raise IllegalOperationException()

        # elif id not in self.blogs: #certain blog id does not exist

        #     raise IllegalOperationException()

        # else:

        #     temp = self.blogs.pop(id) #remove the blog from dictionary

        #     return True #deletion was successful


     #Purpose: Creates a list of all Blogs in the controller's blogs dictionary; Returns: a list of all Blogs in the controller
    def list_blogs(self):

        if self.logged_in == False: #must be logged in to view the list of blogs

            raise IllegalAccessException()

        else:

            return self.blogs.list_blogs()

            # li = [] #initialize an empty list to store blogs

            # for key in self.blogs: #iter through all blog id's

            #     li.append(self.blogs[key]) #add each Blog object to the list

            # return li


     #Purpose: Sets the current Blog; Parameters: id - the id of the Blog to be set. if no id is entered, the current will be set to None; Returns: None if logged_in = False, or if id is not in the blogs dictionrary, True if current is successfully set   
    def set_current_blog(self, id = None):

        if self.logged_in == False: #must be logged in to select a blog

            raise IllegalAccessException()

        elif id not in self.blogs and id != None: #invalid id provided

            raise IllegalOperationException()

        elif id == None: #if no id given, unset current blog

            self.unset_current_blog()

            return True

        else:

            self.current = self.blogs.get(id) #set current blog to the one with given id

            return True


     #Purpose: getting the current blog; Returns: the current Blog
    def get_current_blog(self):
        if self.logged_in == False:
            raise IllegalAccessException()
        else:
            return self.current


     #Purpose: Sets the current Blog to None
    def unset_current_blog(self):
        if self.logged_in == False:
            raise IllegalAccessException()
        else:
            self.current = None
            return True

 #       self.current = None #clear currently active blog

 #       return True #confirm was successful


    #Purpose: Creates a new post in the current Blog by calling the Blog's create_post() method; Parameters: title(str) - title of the post to be created, text(str) - content of the post; Returns: None if logged out or if there is no current Blog, True if post is successfully created
    def create_post(self, title, text):

        if self.logged_in == False: #must be logged in to create a post

            raise IllegalAccessException()

        elif self.current == None: #must have a current blog selected

            raise NoCurrentBlogException()

        else:
		#post creation goes to current Blog instance
            return self.current.create_post(title, text)


	#Purpose: searches for a post with given id in current Blog; Parameters: id(int) - unqiue identifier of post to search for; Returns: None if logged out or no current blog, otherwise if Post object found, or None if not found
    def search_post(self, id):

        if self.logged_in == False: #must be logged in and have a current blog selected

            raise IllegalAccessException()

        elif self.current == None:

            raise NoCurrentBlogException()

        else:

            return self.current.search_post(id) #search to the Blog's search_post() method


     #Purpose: Calls the current Blog's retrieve_posts() method and returns the list; Parameters: keyword(str) - str to search for within the posts; Returns: None if not logged in or no current Blog, a list of all posts in the current blog that contain the given keyword
    def retrieve_posts(self, keyword):

        if self.logged_in == False: #must be logged in

            raise IllegalAccessException()

        elif self.current == None: #must have a current blog selected

            raise NoCurrentBlogException()

        else:

            li = self.current.retrieve_posts(keyword) #search to the Blog's retrieve_posts() method

            return li


    #Purpose: updates a post in the current Blog by calling Blog's update_post() method; Parameters: code(int) - unique code of post to update, title(str) - new title for post, text(str) - new text for post; Returns: None if logged out or no current Blog, otherwise returns result of Blog's update_post
    def update_post(self, code, title = None, text = None):

        if not self.logged_in: #must be logged in and have current blog selected

            raise IllegalAccessException()
        
        elif self.current is None:

            raise NoCurrentBlogException()

        return self.current.update_post(code, title, text) #update to the Blog's method


	#Purpose: deletes a post from current Blog by calling Blog's delete_post() method; Parameters: code(int) - unique code of post to delete; Returns: None if logged out or no current Blog, otherwise return Ture if deletion was successful, False if post was not found
    def delete_post(self, code):

        if not self.logged_in: #must be logged in and have current blog selected

            raise IllegalAccessException()
        
        elif self.current is None:

            raise NoCurrentBlogException()

        return self.current.delete_post(code) #deletion to the Blog's method


	#Purpose: lists all posts in the current Blog by calling the Blog's list_posts() method; Returns: None if logged out or no current Blog, otherwise returns a list of post objects sorted by code in descending order
    def list_posts(self):

        if not self.logged_in: #must be logged in and have a current blog selected

            raise IllegalAccessException()
        
        elif self.current is None:
            raise NoCurrentBlogException()
        
        else:
            return self.current.list_posts() #listing to the Blog's method
