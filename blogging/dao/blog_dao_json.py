from blogging.dao.blog_dao import BlogDAO
from blogging.blog import Blog
from blogging.post import Post
from blogging.exception.illegal_operation_exception import IllegalOperationException
import json
from blogging.dao.blog_decoder import BlogDecoder
from blogging.dao.blog_encoder import BlogEncoder
from blogging.configuration import Configuration

class BlogDAOJSON(BlogDAO):

    def __init__(self, filename = None, test_mode = False):

        self.blogs = {}


#        self.filename = Configuration.blogs_file
        self.filename = filename or Configuration.blogs_file


        self.test_mode = test_mode

        self.autosave = False

        #Add Blog recovery to initialization
#        try:
#            with open(self.filename, 'r') as file:
#                for line in file:
#                    item = json.loads(line, cls=BlogDecoder)
#                    self.blogs.update({item.id : item})

#        except:
#            pass

        if not self.test_mode:  # only load from file if not in test mode

            try:

                with open(self.filename, 'r') as file:

                    for line in file:

                        item = json.loads(line, cls=BlogDecoder)

                        self.blogs[item.id] = item

            except (FileNotFoundError, json.JSONDecodeError):

                pass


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
            self.encode_blogs()

            return self.blogs.get(blog.id)


     #Updates the .json file. For update_blog and delete_blog, we need to rewrite the entire file.
    def encode_blogs(self):

        #Initially clear the .json file
#        with open(self.filename, 'w') as file:
#            file.write("")

        #Then refill the file with updated data
#        with open(self.filename, 'a') as file: 

#            for key in self.blogs: #Iterate through blogs and add each to .json

#                blog_string = json.dumps(self.blogs.get(key), cls=BlogEncoder)

#                file.write('%s\n' % (blog_string))

#        return None

        if self.test_mode:

            return None  # skip file I/O in test mode

        with open(self.filename, 'w') as file:

            file.write("")

        for blog in self.blogs.values():

            with open(self.filename, 'a') as file:

                file.write(json.dumps(blog, cls = BlogEncoder) + "\n")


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

                self.create_blog(blog) #Calls encode_blogs. Don't need to call again here

                return True

            else:
		#update existing blog fields
                temp.name = blog.name

                temp.url = blog.url

                temp.email = blog.email

                self.encode_blogs()

                return True

        else:

            raise IllegalOperationException()

    def delete_blog(self, key):
        #Removing blogs from the file more complex.
        #Try rewriting entire file?

        if len(self.blogs) == 0: #Cannot delete a blog when there are none.

            raise IllegalOperationException()

        elif key not in self.blogs: #certain blog id does not exist

            raise IllegalOperationException()

        else:

            temp = self.blogs.pop(key) #remove the blog from dictionary

            self.encode_blogs()

            return True #deletion was successful

    def list_blogs(self):

        li = [] #initialize an empty list to store blogs

        for key in self.blogs: #iter through all blog id's

                li.append(self.blogs[key]) #add each Blog object to the list

        return li
