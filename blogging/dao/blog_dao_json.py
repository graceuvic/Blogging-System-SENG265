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
        if(id not in self.blogs):
            return None #no blog found with given id

        else:
            return self.blogs.get(id)

    def create_blog(self, blog):
        if(id in self.blogs):
            raise IllegalOperationException() #cannot create blog if id already exists

        else: #Add passed blog to dictionary with id as the key		
            self.blogs.update({blog.id : blog})

            return self.blogs[id]
    
    def retrieve_blogs(self, search_string):
        pass

    def update_blog(self, key, blog):
        pass

    def delete_blog(self, key):
        pass

    def list_blogs(self):
        pass