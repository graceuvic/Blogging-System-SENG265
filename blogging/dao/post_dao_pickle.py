from blogging.dao.post_dao import PostDAO

class PostDAOPickle(PostDAO):

    def __init__(self):
        self.posts = {}

    def search_post(self, key):

        if key not in self.posts: #if code is not a key in posts dictionary, return None

            return None
        
        else: #if code exists, retrieve and return Post object from the dictionary

            return self.posts.get(key)

    def create_post(self, post):
        
        self.posts.update({post.code : post})

        return self.posts.get(post.code)

    def retrieve_posts(self, search_string):
        
        li = [] #initialize an empty list to store matching posts

        for key in self.posts: #iter over all posts in the dictionary
			#count times keyword is in both the title and text
            count = self.posts[key].title.count(search_string) + self.posts[key].text.count(search_string)

            if count > 0: #if keyword appears at least once, add post to list

                li.append(self.posts.get(key))

        return li

    def update_post(self, key, new_title, new_text):

        if key not in self.posts:

            return None

        elif new_title is None:

            self.posts[key].update_post(None, new_text) #calls Post method to update

            return True
		#if only title is given, update only title
        elif new_text is None:

            self.posts[key].update_post(new_title, None) #calls Post method to update

            return True
		#if both title and text are given, update both
        else:

            self.posts[key].update_post(new_title, new_text) #calls Post method to update

            return True

    def delete_post(self, key):
        if key not in self.posts:

            return False
        else:
			#remove the post from the dictionary
            self.posts.pop(key) #pop removes the key-value from the dictionary

            return True

    def list_posts(self):
        
        li = []
		#collect all posts from dictionary
        for key in self.posts:

            li.append(self.posts.get(key)) #get the Post object for current key
		#sort list by post code in descending order
        li.sort(key = lambda post : post.code, reverse = True) #reverse = True makes highest code first

        return li