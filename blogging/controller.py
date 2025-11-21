import hashlib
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

        self.autosave = False #Flag controlling auto saving of blogs or posts

        self.dict = self.load_users() #Loads existing users into a dict from storage

        self.blogs = BlogDAOJSON() #Initalize blog storage using JSON-based DAO

        self.logged_in = False #Tracks if a user is currently logged in

        self.current = None #currently selected blog


    #Copied from Lab 9, Purpose: Loads user credentials from a text file into a dict; Returns: users(dict) - mapping of username(str) to password hash(str)
    def load_users(self):

        users = {} #Initalize an empty dict to store users

        try:

            with open("./blogging/users.txt", "r") as file: #Open users file in read mode

                for line in file: #Iter through each line of the file

                    li = line.split(",") #Split user/hash into two items

                    li[1] = li[1].strip() #Remove any trailing newline/whitespace from hash

                    users.update({li[0] : li[1]}) #Add username and hash to dict

            return users

        except: #if no file exists/if error occurs

            return users #Returns empty


    #Purpose: Sets the controller's logged_in variable to True if the user inputs the correct username and password; Parameters: u - the username, p: the password; Returns: False if already logged in or if username or password is incorrect. True otherwise.
    def login(self,u, p):

        hashed_pw = self.get_password_hash(p) #Hash provided password for comparing

        if(self.logged_in == True): #Already logged in

            raise DuplicateLoginException() #cannot login twice

        elif u not in self.dict: #check if username exists in loaded users dict

            raise InvalidLoginException() #username not found

        elif self.dict.get(u) == hashed_pw: #check if hashed password matches stored hash

            self.logged_in = True # set login to True

            return True #login successful

        else: #password does not match

            raise InvalidLoginException() #invalid login


    #Copied from Lab 9, Purpose: Hashes input password to be used in login method; Parameters: password(str) - plaintext password to be hashed; Returns: hex_dig(str) - hexdecimal str representing hashed password
    def get_password_hash(self, password):

        encoded_password = password.encode('utf-8')     # Convert the password to bytes

        hash_object = hashlib.sha256(encoded_password)      # Choose a hashing algorithm (e.g., SHA-256)

        hex_dig = hash_object.hexdigest()       # Get the hexadecimal digest of the hashed password

        return hex_dig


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

            raise IllegalAccessException() #cannot create blog if user is not logged in

        else:
            return self.blogs.create_blog(Blog(id, name, url, email))


    #Purpose: Checks to see if a blog with the specified id is in the controller's blogs dictionary; Parameters: id -  The id number of the blog to search for; Returns: None if logged_in = False or if there is no Blog with the specified id. A Blog otherwise.
    def search_blog(self, id):

        if(self.logged_in == False):
            raise IllegalAccessException() #cannot search if user is not logged in

        else:
            return self.blogs.search_blog(id)


    #Purpose: Creates a list of all blogs that contain the searched name as part of their names; Purpose: name - the name to be searched; Returns: None if logged_in = False, a list containing all blogs with name in their title otherwise
    def retrieve_blogs(self, name):

        if(self.logged_in == False):

            raise IllegalAccessException() #user must be logged in to search blogs

        else:
            return self.blogs.retrieve_blogs(name)


    #Purpose: Allows the user to update any information in the blog. If the id is updated, the Blog will be removed from the dictionary and a new, Blog with updated information will replace it; Parameters: key - the id of the Blog to be updated, i - the desired Blog id, n - the desired Blog name, u - the desired Blog url, e - the desired Blog email; Returns: False if logged_in = False or if no blog exists with an id that matches key, True if the Blog updates successfully
    def update_blog(self, key, i, n, u, e):

        if self.logged_in == False:

            raise IllegalAccessException() #user must be logged in to update a blog

        if self.current is not None and self.current.id == key:

            raise IllegalOperationException() #cannot modify the currently active blog

        else:

            return self.blogs.update_blog(key, Blog(i, n, u, e))


    #Purpose: Removes a Blog from the controller's blogs dictionary; Parameters: id - the id of the Blog to be removed; Returns: False if logged_in = False, there are no Blogs in blogs, or there is no blog with the specified id, True otherwise
    def delete_blog(self, id):

        if self.logged_in == False: #Must be logged in to delete a blog.

            raise IllegalAccessException()

        elif self.current is not None and self.current.id == id: #cannot delete currently active blog

            raise IllegalOperationException()

        else:
            return self.blogs.delete_blog(id)


     #Purpose: Creates a list of all Blogs in the controller's blogs dictionary; Returns: a list of all Blogs in the controller
    def list_blogs(self):

        if self.logged_in == False: #must be logged in to view the list of blogs

            raise IllegalAccessException()

        else:

            return self.blogs.list_blogs()


     #Purpose: Sets the current Blog; Parameters: id - the id of the Blog to be set. if no id is entered, the current will be set to None; Returns: None if logged_in = False, or if id is not in the blogs dictionrary, True if current is successfully set   
    def set_current_blog(self, id = None):

        if self.logged_in == False: #must be logged in to select a blog

            raise IllegalAccessException()

        elif id not in self.blogs.blogs and id != None: #invalid id provided

            raise IllegalOperationException()

        elif id == None: #if no id given, unset current blog

            self.unset_current_blog()

            return True

        else:

            self.current = self.blogs.blogs.get(id)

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

            #return self.current.search_post(id) #search to the Blog's search_post() method
            return self.current.posts.search_post(id)


     #Purpose: Calls the current Blog's retrieve_posts() method and returns the list; Parameters: keyword(str) - str to search for within the posts; Returns: None if not logged in or no current Blog, a list of all posts in the current blog that contain the given keyword
    def retrieve_posts(self, keyword):

        if self.logged_in == False: #must be logged in

            raise IllegalAccessException()

        elif self.current == None: #must have a current blog selected

            raise NoCurrentBlogException()

        else:

            li = self.current.posts.retrieve_posts(keyword) #search to the Blog's retrieve_posts() method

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
