import unittest
from blogging.blog import Blog
from blogging.post import Post

class BlogTest(unittest.TestCase):

    def test_create_search_post(self):
        b = Blog(1234, "Rolling Scones", "@rollingscones", "scones@snacks.net")

        #Should not be able to search posts when none have been created
        self.assertIsNone(b.search_post(1))

        expected_post_1 = Post(1, "Tender Scones", "My grandmother brought this recipe from...")
        expected_post_2 = Post(2, "Cookies!", "There's no better welcome gift.")
        expected_post_3 = Post(3, "Poppy Kolacz", "An important holiday tradition...")

        #Test creation of 3 posts
        actual_post = b.create_post("Tender Scones", "My grandmother brought this recipe from...")
        self.assertEqual(actual_post, expected_post_1, "Post 1 does not match")
        actual_post = b.create_post("Cookies!", "There's no better welcome gift.")
        self.assertEqual(actual_post, expected_post_2, "")
        actual_post = b.create_post("Poppy Kolacz", "An important holiday tradition...")
        self.assertEqual(actual_post, expected_post_3)

        #Posts should be searchable after creation
        actual_post = b.search_post(1)
        self.assertIsNotNone(actual_post, "Post 1 was not found")
        self.assertEqual(actual_post, expected_post_1, "Wrong Post was retrieved when searching Post 1")
        actual_post = b.search_post(2)
        self.assertIsNotNone(actual_post, "Post 2 was not found")
        self.assertEqual(actual_post, expected_post_2, "Wrong Post was retrieved when searching Post 2")
        actual_post = b.search_post(3)
        self.assertIsNotNone(actual_post, "Post 3 was not found")
        self.assertEqual(actual_post, expected_post_3, "Wrong Post was retrieved when searching Post 3")

    def test_retrieve_posts(self):
        b = Blog(1234, "Rolling Scones", "@rollingscones", "scones@snacks.net")

        #Create some posts
        expected_post_1 = Post(1, "Chocolate Chip Cookies", "A classic desert. My Nana used to make these...")
        expected_post_2 = Post(2, "Making Cannolis", "If you want to do better than Cookies ...")
        expected_post_3 = Post(3, "Traditional Goulash", "This recipe my aunt brought from Hungary...")
        
        b.create_post("Chocolate Chip Cookies", "A classic desert. My Nana used to make these...")
        b.create_post("Making Cannolis", "If you want to do better than Cookies ...")
        b.create_post("Traditional Goulash", "This recipe my aunt brought from Hungary...")

         #Retrieve one Post
        retrieved = b.retrieve_posts("Goulash")
        self.assertEqual(1, len(retrieved), "Wrong number of items retrieved")
        actual_post = retrieved[0]
        self.assertEqual(actual_post, expected_post_3, "Wrong post retrieved")

        #Retrieve 2 of 3 posts
        retrieved = b.retrieve_posts("Cookies")
        self.assertEqual(2, len(retrieved), "2 Posts should be retrieved")
        actual_post = retrieved[0]
        self.assertEqual(actual_post, expected_post_1, "First post wrong")
        actual_post = retrieved[1]
        self.assertEqual(actual_post, expected_post_2, "First post wrong")

        #Retrieve 0 posts
        retrieved = b.retrieve_posts("Lasagna")
        self.assertEqual(0, len(retrieved))

    def test_update_post(self):
        b = Blog(1234, "Rolling Scones", "@rollingscones", "scones@snacks.net")

        #Can't update posts when there are none
        self.assertIsNone(b.update_post(1, "Shepherd's Pie", "An easy dinner to feed the family."))

        #Make some posts to update                
        b.create_post("Chocolate Chip Cookies", "A classic desert. My Nana used to make these...")
        b.create_post("Making Cannolis", "If you want to do better than Cookies ...")
        b.create_post("Traditional Goulash", "This recipe my aunt brought from Hungary...")

        #Update title
        self.assertTrue(b.update_post(1, "Shortbread", "A classic desert. My Nana used to make these..."), "Update title")
        #Update text
        self.assertTrue(b.update_post(3, "Traditional Goulash", "My mom used to tell me about how she followed her aunt..."), "Update text")
        #update both
        self.assertTrue(b.update_post(2, "Shepherd's Pie", "An easy dinner to feed the family."), "Update both")

    def test_delete_post(self):
        b = Blog(1234, "Rolling Scones", "@rollingscones", "scones@snacks.net")

        #Try to delete a post when there are none
        self.assertFalse(b.delete_post(1), "Delete non-existant")

        #Create some posts to delete
        b.create_post("Chocolate Chip Cookies", "A classic desert. My Nana used to make these...")
        b.create_post("Making Cannolis", "If you want to do better than Cookies ...")
        b.create_post("Traditional Goulash", "This recipe my aunt brought from Hungary...")

        #Delete most recent, make sure it can't be searched
        self.assertTrue(b.delete_post(3), "Most recent post deletion")
        self.assertIsNone(b.search_post(3), "Post 3 still in Blog")

        #Delete the rest, oldest first
        self.assertTrue(b.delete_post(1), "Post 1 deletion")
        self.assertIsNone(b.search_post(1), "Post 1 found")
        self.assertTrue(b.delete_post(2), "Post 2 deletion")
        self.assertIsNone(b.search_post(2), "Post 2 found")

    def test_list_posts(self):
        b = Blog(1234, "Rolling Scones", "@rollingscones", "scones@snacks.net")
        #Expected Posts
        expected_post_1 = Post(1, "Chocolate Chip Cookies", "A classic desert. My Nana used to make these...")
        expected_post_2 = Post(2, "Making Cannolis", "If you want to do better than Cookies ...")
        expected_post_3 = Post(3, "Traditional Goulash", "This recipe my aunt brought from Hungary...")

         #Create empty list
        li = b.list_posts()
        self.assertEqual(0, len(li), "No items")

         #Add some posts
        b.create_post("Chocolate Chip Cookies", "A classic desert. My Nana used to make these...")
        b.create_post("Making Cannolis", "If you want to do better than Cookies ...")
        b.create_post("Traditional Goulash", "This recipe my aunt brought from Hungary...")

        li = b.list_posts()
        self.assertEqual(3, len(li), "3 item list")
        actual_post = li[2]
        self.assertEqual(actual_post, expected_post_1, "Post 1 not first")
        actual_post = li[0]
        self.assertEqual(actual_post, expected_post_3, "Post 3 not last")

        #Delete a post and check the length
        self.assertTrue(b.delete_post(3))
        li = b.list_posts()
        self.assertEqual(2, len(li))
        actual_post = li[0]
        self.assertEqual(actual_post, expected_post_2)

    def test_str(self):
        b = Blog(1234, "Rolling Scones", "@rollingscones", "scones@snacks.net")
        expected_str = "Blog[1234] 'Rolling Scones'"
        self.assertEqual(str(b), expected_str, "__str__ output incorrect")

    def test_repr(self):
        b = Blog(1234, "Rolling Scones", "@rollingscones", "scones@snacks.net")
        expected_repr = "Blog[1234] 'Rolling Scones'"
        self.assertEqual(repr(b), expected_repr, "__repr__ output incorrect")



if __name__ == '__main__':
	unittest.main()

