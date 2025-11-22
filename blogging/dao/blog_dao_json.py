from blogging.dao.blog_dao import BlogDAO
from blogging.blog import Blog
from blogging.post import Post
from blogging.exception.illegal_operation_exception import IllegalOperationException
import json
from blogging.dao.blog_decoder import BlogDecoder
from blogging.dao.blog_encoder import BlogEncoder
from blogging.configuration import Configuration

class BlogDAOJSON(BlogDAO):

    #Purpose: initalizes the BlogDAOJSON, loading blogs from JSON file if autosave enabled
    def __init__(self):

        self.blogs = {} #Dict storing Blog objects (key: blog ID, value: Blog instance)

        self.filename = Configuration.blogs_file #JSON file path for persisting blogs

        self.autosave = Configuration.autosave #Possibly autosaves changes to the JSON file

        if self.autosave:

            try:
                #attempt to read each blog from JSON file
                with open(self.filename, 'r') as file:

                    for line in file:
                        #decode JSON line into Blog object
                        item = json.loads(line, cls = BlogDecoder)
                        #Add blog to dict with its ID as key
                        self.blogs.update({item.id : item})
            except:
                #Ignore errors if file does not exist or cannot read
                pass


    #Purpose: search for a blog by its ID; Parameters: key(int) - unique identifier of the blog to search for; Returns: Blog object if found, None if no blog exists with given ID
    def search_blog(self, key):

        if(key not in self.blogs):

            return None #no blog found with given id

        else:

            return self.blogs.get(key)


    #Purpose: add a new blog to the system; Parameters: blog(Blog) - the Blog object to be added; Returns: Blog object that was added or Raises IllegalOperationException if a blog with same ID exists
    def create_blog(self, blog):

        if(blog.id in self.blogs):

            raise IllegalOperationException() #cannot create blog if id already exists

        else: #Add passed blog to dictionary with id as the key

            self.blogs.update({blog.id : blog})
            #if autosave is enabled, update the JSON file
            if self.autosave:
                self.encode_blogs()

            return self.blogs.get(blog.id)


    #Purpose: save all blogs in the system to the JSON file, this rewrites the entire file to reflect current state; Returns: None
    def encode_blogs(self):

        #Initially clear the .json file
        with open(self.filename, 'w') as file:

            file.write("")

        #Then refill the file with updated data
        with open(self.filename, 'a') as file: 

            for key in self.blogs: #Iterate through blogs and add each to .json

                blog_string = json.dumps(self.blogs.get(key), cls=BlogEncoder) #convert blog to JSON str

                file.write('%s\n' % (blog_string)) #write JSON str to file

        return None


    #Purpose: retrieve all blogs with name containing given search str; Parameters: search_string(str) - keyword to search for in blog names; Returns: li(list) - list of Blog objects matching search criteria
    def retrieve_blogs(self, search_string):

        li = [] #list to store matching blogs

        for key in self.blogs: #iter through all blogs in dictionary

            count = self.blogs[key].name.count(search_string) #count times of name in blogs name

            if (count > 0): #if search_string appears at least once

                li.append(self.blogs[key]) #add matching blog to list

        return li


    #Purpose: update an existing blog's info or change its ID; Parameters: key(int) - current ID of blog to update, blog(Blog) - Blog object containing updated info; Returns: boolean - True if update was successful or Raises IllegalOperationException if new ID already exists/the blog to update does not exist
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

                if self.autosave:

                    self.encode_blogs() #save changes to file if autosave is enabled

                return True

        else:

            raise IllegalOperationException()


    #Purpose: delete a blog from the system by its ID; Parameters: key(int) - unique ID of blog to delete; Returns: boolean - True if deletion was successful or raises IllegalOperationException if no blogs/blog ID does not exist
    def delete_blog(self, key):
        #Removing blogs from the file more complex.
        #Try rewriting entire file?

        if len(self.blogs) == 0: #Cannot delete a blog when there are none.

            raise IllegalOperationException()

        elif key not in self.blogs: #certain blog id does not exist

            raise IllegalOperationException()

        else:

            temp = self.blogs.pop(key) #remove the blog from dictionary

            if self.autosave:

                self.encode_blogs() #save changes to file if autosave is enabled

            return True #deletion was successful


    #Purpose: list blogs currently stored; Returns: li(list) - list of Blog objects
    def list_blogs(self):

        li = [] #initialize an empty list to store blogs

        for key in self.blogs: #iter through all blog id's

                li.append(self.blogs[key]) #add each Blog object to the list

        return li
