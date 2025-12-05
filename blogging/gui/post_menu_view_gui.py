
from PyQt6.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPlainTextEdit, QPushButton, QInputDialog, QMessageBox)
from PyQt6.QtCore import pyqtSignal


class PostMenuWidgetGUI(QWidget):

    #Signal emitted when user requests post update (passes blog object)
    update_post_requested = pyqtSignal(object, int)
    #signal emitted when user finishes editing a blog and returns to blog menu
    finish_editing = pyqtSignal()


    #Purpose: initalize the post-management screen for a selected blog; Parameters: controller(Controller) - the application controller that performs post operations, parent - parent widget in the Qt hierarchy (default None)
    def __init__(self, controller, parent = None):

        super().__init__(parent)

        self.controller = controller #Controller for post operations
        self.current_blog = None #blog currently being viewed/edited

        self._build_ui() #build and arrange UI elements


    #Purpose: build the visual layout for post-management screen
    def _build_ui(self) -> None:

        layout = QHBoxLayout(self) #two-column main layout
        #posts display
        posts_layout = QVBoxLayout()

        self.posts_label = QLabel("Posts for Selected Blog")
        self.posts_plain_text = QPlainTextEdit()
        self.posts_plain_text.setReadOnly(True) #posts are view-only

        posts_layout.addWidget(self.posts_label)
        posts_layout.addWidget(self.posts_plain_text)
        #action buttons
        buttons_layout = QVBoxLayout()

        self.button_add_post = QPushButton("Add Post")
        self.button_retrieve_posts = QPushButton("Search Posts by Content")
        self.button_change_post = QPushButton("Change Post")
        self.button_remove_post = QPushButton("Delete Post")
        self.button_finish_edit = QPushButton("Finish Editing Blog")
        self.button_posts_back = QPushButton("Return to posts")
        #add buttons to layout
        buttons_layout.addWidget(self.button_add_post)
        buttons_layout.addWidget(self.button_retrieve_posts)  # not implemented yet
        buttons_layout.addWidget(self.button_change_post)      # not implemented yet
        buttons_layout.addWidget(self.button_remove_post)
        buttons_layout.addWidget(self.button_finish_edit)
        buttons_layout.addWidget(self.button_posts_back)
        buttons_layout.addStretch() #push buttons to top
        #combine the two columns into main layout
        layout.addLayout(posts_layout)
        layout.addLayout(buttons_layout)

        #connections
        self.button_add_post.clicked.connect(self.add_post_button_clicked)
        self.button_remove_post.clicked.connect(self.remove_post_button_clicked)
        self.button_finish_edit.clicked.connect(self.finish_editing_blog_clicked)
        self.button_retrieve_posts.clicked.connect(self.button_retrieve_posts_clicked)
        self.button_posts_back.clicked.connect(self.load_posts_for_current_blog)
        self.button_change_post.clicked.connect(self.button_change_post_clicked)

        self.button_posts_back.hide()


    #Purpose: set the currently selected blog for post management and immediately load all posts belonging to that blog; Parameters: blog(Blog) - the blog object whose posts will be displayed and edited
    def set_blog(self, blog) -> None:

        self.current_blog = blog #store active blog
        self.load_posts_for_current_blog() #refresh post display


    #Purpose: populate the post viewer with all posts belonging to current blog
    def load_posts_for_current_blog(self) -> None:

        #clear previous contents
        self.posts_plain_text.clear()
        self.button_posts_back.hide()
        #if no active blog, show message and exit
        if not self.current_blog:
            self.posts_plain_text.setPlainText("No blog selected.")
            return
        #update label to show name and ID of current blog
        self.posts_label.setText(f"Posts for {self.current_blog.name} Blog: ID {self.current_blog.id}")
        #attempt to retrieve posts belonging to current blog
        try:
            posts = self.controller.list_posts()

        except Exception:
            posts = []
        #if no posts exist, display message
        if not posts:
            self.posts_plain_text.setPlainText("No posts available for this blog. Try adding one!")
            return
        #format post data into readable blocks
        lines = []
        for post in posts:
            lines.append(f"Post ID: {post.code}")
            lines.append(f"Title: {post.title}")
            lines.append(f"Content:\n{post.text}")
            lines.append("-" * 40)
        #display full formated post list
        self.posts_plain_text.setPlainText("\n".join(lines))


    #Purpose: handle the creation of a new post for current blog
    def add_post_button_clicked(self) -> None:

        #cannot add post if no blog is active
        if not self.current_blog:
            QMessageBox.information(self, "Add Post", "No blog is currently selected.")
            return
        #Prompt for post title
        title, ok = QInputDialog.getText(self, "Add Post", "Enter the Post Title:")

        if not ok or not title.strip(): #user cancelled or entered empty title
            return
        #Prompt for post content (multiline)
        content, ok = QInputDialog.getMultiLineText(self, "Add Post", "Enter the Post Content:")

        if not ok or not content.strip(): #user cancelled or entered empty content
            return
        #attempt to create post through controller
        try:
            self.controller.create_post(title.strip(), content.strip())

        except Exception as e:
            QMessageBox.warning(self, "Add Post", f"Error adding post: {e}")
            return
        #notify user and refresh display
        QMessageBox.information(self, "Add Post", "Post added successfully.")
        self.load_posts_for_current_blog()


    #Purpose: handle deletion of a post from current blog
    def remove_post_button_clicked(self) -> None:

        #cannot delete post if no blog active
        if not self.current_blog:
            QMessageBox.information(self, "Delete Post", "No blog is currently selected.")
            return
        #ask user which post ID to remove
        post_id, ok = QInputDialog.getInt(self, "Delete Post", "Enter the Post ID:")

        if not ok: #user cancelled
            return
        #retrieve all posts for this blog
        try:
            posts = self.controller.list_posts()

        except Exception:
            posts = []
        #check whether post with that ID exists
        exists = False

        for post in posts:

            if int(post.code) == int(post_id):
                exists = True
                break

        if not exists:
            QMessageBox.warning(self, "Delete Post", f"No Post with ID {post_id}")
            return
        #attempt deletion through controller
        try:
            self.controller.delete_post(post_id)

        except Exception as e:
            QMessageBox.warning(self, "Delete Post", f"Error deleting post: {e}")
            return
        #notify user and refresh visible posts
        QMessageBox.information(self, "Delete Post", f"Post ID {post_id} deleted successfully.")
        self.load_posts_for_current_blog()


    #Purpose: handle the action of finishing post editing for current blog
    def finish_editing_blog_clicked(self) -> None:

        #attempt unset current blog in the controller
        try:
            self.controller.unset_current_blog()

        except Exception:
            #ignore underlying errors
            pass
        #clear GUI's internal blog reference
        self.current_blog = None
        #notify parent GUI that editing is finished
        self.finish_editing.emit()


    #Purpose: retrieve and display all posts from current blog whose content or title contains given search str from user
    def button_retrieve_posts_clicked(self) -> None:

        #ask user for search term (empty str if cancel pressed)
        search_string, ok = QInputDialog.getText(self, "Search Posts", "Search: ")
        #perform search (controller handles if search is empty)
        retrieved = self.controller.retrieve_posts(search_string)

        #clear previous contents
        self.posts_plain_text.clear()

        #if no active blog, show message and exit
        if not self.current_blog:
            self.posts_plain_text.setPlainText("No blog selected.")
            return

        #update label to show name and ID of current blog
        self.posts_label.setText(f"Posts containing {search_string}: ")
        self.button_posts_back.show() #shows "back" button to return

        #if no posts exist, display message
        if not retrieved:
            self.posts_plain_text.setPlainText(f"No posts contain {search_string}.")
            return

        #format post data into readable blocks
        lines = []
        for post in retrieved:
            lines.append(f"Post ID: {post.code}")
            lines.append(f"Title: {post.title}")
            lines.append(f"Content:\n{post.text}")
            lines.append("-" * 40)

        #display full formated post list
        self.posts_plain_text.setPlainText("\n".join(lines))
        pass


    #Purpose: allow user to edit an existing post bu entering its ID
    def button_change_post_clicked(self) -> None:

        #make sure there is a current blog
        if not self.current_blog:
            QMessageBox.information(self, "Delete Post", "No blog is currently selected.")
            return

        #ask user for post ID they want to modify
        post_id, ok = QInputDialog.getInt(self, "Edit post", "Enter ID of post to edit")

        if not ok: #user cancelled
            return

        #retrieve post from the controller
        post = self.controller.search_post(post_id)

        # Make sure input points to a valid post
        if not post:
            QMessageBox.warning(self, "Post not Found", "Blog has no post with this ID")
            return

        #notify main GUI to open update-post screen
        self.update_post_requested.emit(self.current_blog, post_id)


