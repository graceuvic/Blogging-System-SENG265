from blogging.dao.post_dao import PostDAO
from blogging.post import Post
from blogging.configuration import Configuration
from pickle import load, dump

class PostDAOPickle(PostDAO):

    #Purpose: initalizes a new PostDAOPickle instance for managing posts in a blog; Parameters: blog(Blog) - Blog object to which posts belong
    def __init__(self, blog):

        self.blog = blog #store reference to parent blog

        self.posts = {} #dict to store posts (key: post.code, value: Post object)

        self.next_code = 1 #next avail unique post code

        self.autosave = Configuration.autosave #whether autosave is enabled (from config)

        self.filename = s = Configuration.records_path + '/posts' + Configuration.records_extension #file path where posts for this blog are stored
        #load existing posts if autosave is enabled and file exists
        if self.autosave:

            try:

                with open(self.filename, 'rb') as file:

                    self.posts = load(file)

            except:
                #if file is missing or unreadable, start with empty posts
                pass


    #Purpose: search for post in DAO by its unique code; Parameters: key(int) - unique code of post to search for; Returns: Post or None
    def search_post(self, key):

        if key not in self.posts: #if code is not a key in posts dictionary, return None

            return None

        else: #if code exists, retrieve and return Post object from the dictionary

            return self.posts.get(key)


    #Purpose: add new post to the DAO; Parameters: post(Post) - the Post object to add; Returns: Post - Post object that was added
    def create_post(self, post):
        #add Post object to the dict with its code as the key
        self.posts.update({post.code : post})

        if self.autosave:
            self.store_posts()

        return self.posts.get(post.code)


    #Purpose: Saves posts dictionary into a .dat file; Returns: None
    def store_posts(self):

        with open(self.filename, 'wb') as file:

            dump(self.posts, file)

        return None


    #Purpose: retrieve all posts from blog with title or text containing given keyword; Parameters: search_string(str) - the keyword to search for in post titles and text; Returns: li(list) - list of Post objects containing the search str in their title or text
    def retrieve_posts(self, search_string):

        li = [] #initialize an empty list to store matching posts

        for key in self.posts: #iter over all posts in the dictionary
			#count times keyword is in both the title and text
            count = self.posts[key].title.count(search_string) + self.posts[key].text.count(search_string)

            if count > 0: #if keyword appears at least once, add post to list

                li.append(self.posts.get(key))

        return li


    #Purpose: update the title and/or the text of a post identified by its code; Parameters: key(int) - unique code of post to update, new_title - new title for the post but if None then title is unchanged, new_text - new text for post but if None then text is unchanged
    def update_post(self, key, new_title, new_text):

        if key not in self.posts: #check if post exists

            return None
        #update only the text if title is None
        elif new_title is None:

            self.posts[key].update_post(None, new_text) #calls Post method to update

            if self.autosave:
                self.store_posts()

            return True
        #if only title is given, update only title
        elif new_text is None:

            self.posts[key].update_post(new_title, None) #calls Post method to update

            if self.autosave:
                self.store_posts()

            return True
        #if both title and text are given, update both
        else:

            self.posts[key].update_post(new_title, new_text) #calls Post method to update

            if self.autosave:

                self.store_posts()

            return True


    #Purpose: delete post from the collection using its code; Parameters: key(int) - unique code of post to delete; Returns: boolean - True if post was successfully deleted but False if post does not exist
    def delete_post(self, key):

        if key not in self.posts: #check if post exists

            return False

        else:
			#remove the post from the dictionary
            self.posts.pop(key) #pop removes the key-value from the dictionary

            if self.autosave:

                self.store_posts()

            return True


    #Purpose: return all posts in the collection as a list, sorted by their unique code in descending order; Returns: li(list) - list of Post objects sorted by code, highest code first
    def list_posts(self):

        li = [] #initalize an empty list to collect Post object
		#collect all posts from dictionary
        for key in self.posts:

            li.append(self.posts.get(key)) #get the Post object for current key
		#sort list by post code in descending order
        li.sort(key = lambda post : post.code, reverse = True) #reverse = True makes highest code first

        return li
