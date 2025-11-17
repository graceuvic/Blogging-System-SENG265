from blogging.dao.blog_dao import BlogDAO
from blogging.blog import Blog
from blogging.post import Post
from blogging.exception.invalid_logout_exception import InvalidLogoutException
from blogging.exception.invalid_login_exception import InvalidLoginException
from blogging.exception.duplicate_login_exception import DuplicateLoginException
from blogging.exception.illegal_access_exception import IllegalAccessException
from blogging.exception.illegal_operation_exception import IllegalOperationException
from blogging.exception.no_current_blog_exception import NoCurrentBlogException

class BlogDAOJSON(BlogDAO):
    def __init__(self):
        self.blogs = {}

    def search_blog(self, key):
        if(key not in self.blogs):
            return None #no blog found with given id

        else:
            return self.blogs.get(key)

    def create_blog(self, blog):
        if(blog.id in self.blogs):
            raise IllegalOperationException() #cannot create blog if id already exists

        else: #Add passed blog to dictionary with id as the key            		
            self.blogs.update({blog.id : blog})

            return self.blogs.get(blog.id)
    
    def retrieve_blogs(self, search_string):
        li = [] #list to store matching blogs

        for key in self.blogs: #iter through all blogs in dictionary

            count = self.blogs[key].name.count(search_string) #count times of name in blogs name

            if (count > 0):

                li.append(self.blogs[key]) #add matching blog to list

        return li

    def update_blog(self, key, blog):

        if key != blog.id and blog.id in self.blogs:

            raise IllegalOperationException() #prevent multiple of same id when changing blog id

        temp = self.search_blog(key) #find the existing blog by id

        if temp:

            if key != blog.id: #if the ID is changed, the blog must be removed and re-added to the dictionary

                temp = self.blogs.pop(key)

                self.create_blog(blog)

                return True

            else:
		#update existing blog fields
                temp.name = blog.name

                temp.url = blog.url

                temp.email = blog.email

                return True

        else:

            raise IllegalOperationException()

    def delete_blog(self, key):

        if len(self.blogs) == 0: #Cannot delete a blog when there are none.

            raise IllegalOperationException()

        elif key not in self.blogs: #certain blog id does not exist

            raise IllegalOperationException()

        else:

            temp = self.blogs.pop(key) #remove the blog from dictionary

            return True #deletion was successful

    def list_blogs(self):
        
        li = [] #initialize an empty list to store blogs

        for key in self.blogs: #iter through all blog id's

                li.append(self.blogs[key]) #add each Blog object to the list

        return li