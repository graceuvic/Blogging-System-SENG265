import sys
from blogging.configuration import Configuration

from blogging.controller import Controller #added

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QLabel, QLineEdit, QPushButton, QMessageBox, QHBoxLayout, QVBoxLayout, QGridLayout, QInputDialog, QTableView, QPlainTextEdit

from PyQt6.QtGui import QStandardItemModel, QStandardItem

class BloggingGUI(QMainWindow):

    #Purpose: set up config for autosave, create controller to interact with model, initalize gui state, build all widgets/layouts with calls
    def __init__(self):

        #Given code section
        super().__init__()
        # set autosave to True to ensure persistence is working
        self.configuration = Configuration()
        self.configuration.__class__.autosave = True
        # Continue here with your code!

        self.controller = Controller() #controller handles login/logout, also blog/post interactions

        self.setWindowTitle("Blogging System") #window title for the GUI

        self._logged_in = False #track whether a user is currently logged in

        self.current_blog = None

        self._blogs_cache = []

        self._init_ui() #build the login interface and connect signals


    #Purpose: build and initalize login part of GUI, create all widgets for user login, arrage widgets in horizontal and vertical layouts, set central widget off main window, connect login/logout buttons to their respective slot methods, disable blog/post widgets until user successfully logs in
    def _init_ui(self) -> None: #setting up the login UI and main layout

        self.login_widget = QWidget()

        login_layout = QHBoxLayout(self.login_widget)

        label_username = QLabel("Username")
        self.text_username = QLineEdit() #input field for username

        label_password = QLabel("Password")
        self.text_password = QLineEdit() #input field for password
        self.text_password.setEchoMode(QLineEdit.EchoMode.Password) #masks the password input

        self.button_login = QPushButton("Login")
        self.button_quit = QPushButton("Quit")

        #add login widgets side-by-side
        login_layout.addWidget(label_username)
        login_layout.addWidget(self.text_username)

        login_layout.addWidget(label_password)
        login_layout.addWidget(self.text_password)

        login_layout.addWidget(self.button_login)
        login_layout.addWidget(self.button_quit)

#UPDATE BLOG LAYOUT
        self.update_blog_widget = QWidget()
        update_blog_layout = QHBoxLayout(self.update_blog_widget)
        update_blog_labels = QVBoxLayout()
        update_blog_inputs = QVBoxLayout()

        #Create labels and line edits
        label_blog_id = QLabel("ID:")
        self.text_blog_id = QLineEdit()

        label_blog_name = QLabel("Name:")
        self.text_blog_name = QLineEdit()

        label_blog_url = QLabel("URL:")
        self.text_blog_url = QLineEdit()

        label_blog_email = QLabel("Email:")
        self.text_blog_email = QLineEdit()

        #Create Buttons and connect to slots
        self.change_blog_enter = QPushButton("Enter")
        self.change_blog_cancel = QPushButton("Cancel")

        self.change_blog_enter.clicked.connect(self.change_blog_enter_clicked)
        self.change_blog_cancel.clicked.connect(self.change_blog_cancel_clicked)

        #add above to layouts
        update_blog_labels.addWidget(label_blog_id)
        update_blog_labels.addWidget(label_blog_name)
        update_blog_labels.addWidget(label_blog_url)
        update_blog_labels.addWidget(label_blog_email)
        update_blog_labels.addWidget(self.change_blog_enter)

        update_blog_inputs.addWidget(self.text_blog_id)
        update_blog_inputs.addWidget(self.text_blog_name)
        update_blog_inputs.addWidget(self.text_blog_url)
        update_blog_inputs.addWidget(self.text_blog_email)
        update_blog_inputs.addWidget(self.change_blog_cancel)

        update_blog_layout.addLayout(update_blog_labels, 1)
        update_blog_layout.addLayout(update_blog_inputs, 2)


#MAIN LAYOUT

        self.menu_widget = QWidget()
        menu_layout = QHBoxLayout(self.menu_widget)

        blogs_layout = QVBoxLayout()
        blogs_label = QLabel("Blogs: Double Click and start Writing!")
        self.blog_table_view = QTableView()
        self.blog_table_view.setEditTriggers(QTableView.EditTrigger.NoEditTriggers)
        self.blog_table_view.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        self.blog_table_view.setSelectionMode(QTableView.SelectionMode.SingleSelection)
        blogs_layout.addWidget(blogs_label)
        blogs_layout.addWidget(self.blog_table_view)

        buttons_layout = QVBoxLayout()

        #Create buttons
        self.button_add_blog = QPushButton("Add New Blog")
        self.button_search_blog_id = QPushButton("Search Blog by ID")
        self.button_search_blog_name = QPushButton("Search Blogs by Name")
        self.button_change_blog = QPushButton("Change Blog Data")
        self.button_remove_blog = QPushButton("Delete Blog")

        self.button_edit_blog = QPushButton("Edit Blog")
        self.button_logout = QPushButton("Logout")

        self.button_back = QPushButton("Back")

        #Add buttons to layout
        buttons_layout.addWidget(self.button_add_blog)
        buttons_layout.addWidget(self.button_search_blog_id)
        buttons_layout.addWidget(self.button_search_blog_name)
        buttons_layout.addWidget(self.button_change_blog)
        buttons_layout.addWidget(self.button_remove_blog)
        buttons_layout.addWidget(self.button_edit_blog)
        buttons_layout.addWidget(self.button_logout)
        buttons_layout.addWidget(self.button_back)

        buttons_layout.addStretch()

        menu_layout.addLayout(blogs_layout)
        menu_layout.addLayout(buttons_layout)

        self.edit_blog_widget = QWidget()
        post_menu_layout = QHBoxLayout(self.edit_blog_widget)

        posts_layout = QVBoxLayout()
        self.posts_label = QLabel("Posts for Selected Blog")
        self.posts_plain_text = QPlainTextEdit()
        self.posts_plain_text.setReadOnly(True)

        posts_layout.addWidget(self.posts_label)
        posts_layout.addWidget(self.posts_plain_text)

        post_buttons_layout = QVBoxLayout()


        self.button_add_post = QPushButton("Add Post")
        self.button_retrieve_posts = QPushButton("Search Posts by Content")
        self.button_change_post = QPushButton("Change Post")
        self.button_remove_post = QPushButton("Delete Post")
        self.button_finish_edit = QPushButton("Finish Editing Blog")

        post_buttons_layout.addWidget(self.button_add_post)
        post_buttons_layout.addWidget(self.button_retrieve_posts)
        post_buttons_layout.addWidget(self.button_change_post)
        post_buttons_layout.addWidget(self.button_remove_post)
        post_buttons_layout.addWidget(self.button_finish_edit)

        post_buttons_layout.addStretch()

        post_menu_layout.addLayout(posts_layout)
        post_menu_layout.addLayout(post_buttons_layout)

        main_layout = QVBoxLayout()

        main_layout.addWidget(self.login_widget)

        main_layout.addWidget(self.menu_widget)

        main_layout.addWidget(self.edit_blog_widget)

        main_layout.addWidget(self.update_blog_widget)

        self.menu_widget.hide()
        self.edit_blog_widget.hide()
        self.update_blog_widget.hide()
        self.button_back.hide() #Only want this visible when a search is up

        #set layout into a central widget
        central = QWidget()
        central.setLayout(main_layout)
        self.setCentralWidget(central)

        #connect buttons to their slots
        self.button_login.clicked.connect(self.login_button_clicked)
        self.button_quit.clicked.connect(self.quit_button_clicked)
        self.button_logout.clicked.connect(self.logout_button_clicked)
        self.button_edit_blog.clicked.connect(self.edit_blog_button_clicked)
        self.button_finish_edit.clicked.connect(self.finish_editing_blog_clicked)
        self.button_add_blog.clicked.connect(self.add_blog_button_clicked)
        self.button_add_post.clicked.connect(self.add_post_button_clicked)
        self.button_remove_blog.clicked.connect(self.remove_blog_button_clicked)
        self.button_search_blog_id.clicked.connect(self.search_by_id_clicked)
        self.button_back.clicked.connect(self.refresh_blog_table)
        self.button_search_blog_name.clicked.connect(self.button_search_blog_name_clicked)
        self.button_change_blog.clicked.connect(self.button_change_blog_clicked)
        self.button_remove_post.clicked.connect(self.remove_post_button_clicked)

        self.blog_table_view.doubleClicked.connect(self.blog_row_double_clicked)

        #disable blog/post UI parts until login
        self.set_blog_post_widgets_enabled(False)


    def set_blog_post_widgets_enabled(self, enabled: bool) -> None:

        pass


    def refresh_blog_table(self) -> None:

        model = QStandardItemModel()
        self._blogs_cache = []
        self.current_blog = None
        self.controller.unset_current_blog()

        try:
            blogs = self.controller.list_blogs()

        except Exception:
            blogs = []

        if not blogs:

            model.setColumnCount(1)
            model.setHorizontalHeaderLabels(["Blogs"])
            item = QStandardItem("No Blogs Available, try making one!")
            item.setEditable(False)
            model.appendRow(item)

        else:
            self._blogs_cache = blogs

            model.setColumnCount(4)
            model.setHorizontalHeaderLabels(["ID", "Name", "URL", "Email"])

            for blog in blogs:

                row_items = [QStandardItem(str(blog.id)), QStandardItem(str(blog.name)), QStandardItem(str(blog.url)), QStandardItem(str(blog.email))]
                for item in row_items:

                    item.setEditable(False)

                model.appendRow(row_items)

        self.blog_table_view.setModel(model)
        self.blog_table_view.resizeColumnsToContents()
        self.button_back.hide()



    def load_posts_for_current_blog(self) -> None:

        self.posts_plain_text.clear()

        if not self.current_blog:
            self.posts_plain_text.setPlainText("No blog selected.")
            return

        self.posts_label.setText(f"Posts for {self.current_blog.name} Blog: ID {self.current_blog.id}")

        try:
            posts = self.controller.list_posts()

        except Exception:
            posts = []

        if not posts:
            self.posts_plain_text.setPlainText("No posts available for this blog. Try adding one!")
            return

        lines = []
        for post in posts:

            lines.append(f"Post ID: {post.code}")
            lines.append(f"Title: {post.title}")
            lines.append(f"Content:\n{post.text}")
            lines.append("-" * 40)

        self.posts_plain_text.setPlainText("\n".join(lines))


    #Purpose: handle login attemp when the Login button is clicked
    def login_button_clicked(self) -> None:
        #get trimmed username and password text from input fields
        username = self.text_username.text().strip()
        password = self.text_password.text().strip()
        #ask controller to validate credentials
        try:
            success = self.controller.login(username, password)

        except Exception as e:
            QMessageBox.warning(self, "Login Failed", "Invalid Username or Password")
            self.text_username.setText("")
            self.text_password.setText("")
            return

        if success:
            #mark current session as logged in
            self._logged_in = True
            QMessageBox.information(self, "Login", "Login successful.")

            self.login_widget.hide()
            self.menu_widget.show()

            self.refresh_blog_table()

            self.set_blog_post_widgets_enabled(True)

        else:
            #show error and clear the username and password fields
            QMessageBox.warning(self, "Login Failed", "Invalid username or password.")

            self.text_username.setText("")
            self.text_password.setText("")


    #Purpose: handle logout action when the Logout button is clicked
    def logout_button_clicked(self) -> None:
        #attempt controller logout
        try:

            self.controller.logout()

        except Exception:
            #ignore controller logout issues, gui still resets properly
            pass
        #update internal state, and tells user
        self._logged_in = False
        QMessageBox.information(self, "Logout", "You have been logged out.")
        #re-enable login inputs and disable logout button
        self.menu_widget.hide()
        self.edit_blog_widget.hide()
        self.login_widget.show()

        self.text_username.setEnabled(True)
        self.text_password.setEnabled(True)
        #clear login fields
        self.text_username.setText("")
        self.text_password.setText("")
        #disable blog/post widgets, until next successful login
        self.set_blog_post_widgets_enabled(False)


    def quit_button_clicked(self) -> None:

        QApplication.quit()


    def blog_row_double_clicked(self, index) -> None:

        if not self._blogs_cache:
            return

        row = index.row()

        if row < 0 or row >= len(self._blogs_cache):
            return

        self.current_blog = self._blogs_cache[row]

        #self.controller.current = self.current_blog

        try:
            self.controller.set_current_blog(self.current_blog.id)

        except Exception as e:
            QMessageBox.warning(self, "Set Current Blog", f"Error: {e}")
            return

        self.menu_widget.hide()
        self.edit_blog_widget.show()
        self.load_posts_for_current_blog()


    def edit_blog_button_clicked(self) -> None:

        id, ok = QInputDialog.getInt(self, "Edit Blog", "Enter the Blog ID:")
        if not ok:
            return

        blog = self.controller.search_blog(id)

        if blog is None:
            QMessageBox.information(self, "Edit Blog", f"There is no blog registered with ID {id}")
            return

        self.current_blog = blog

        try:
            self.controller.set_current_blog(id)

        except Exception as e:
            QMessageBox.warning(self, "Edit Blog", f"Error setting current blog: {e}")

        #self.controller.current = blog

        self.menu_widget.hide()
        self.edit_blog_widget.show()
        self.load_posts_for_current_blog()


    def finish_editing_blog_clicked(self) -> None:

        #self.current_blog = None
        self.controller.unset_current_blog()
        self.current_blog = None

        try:
            self.controller.unset_current_blog()

        except Exception:
            pass

        self.edit_blog_widget.hide()

        self.menu_widget.show()

        self.refresh_blog_table()


    def add_blog_button_clicked(self) -> None:

        id, ok = QInputDialog.getInt(self, "Add New Blog", "Enter the Blog ID:")
        if not ok:

            return

        name, ok = QInputDialog.getText(self, "Add New Blog", "Enter the Blog Name")
        if not ok:

            return

        url, ok = QInputDialog.getText(self, "Add New Blog", "Enter the Blog URL:")
        if not ok:
            return

        email, ok = QInputDialog.getText(self, "Add New Blog", "Enter the Blog Email:")
        if not ok:
            return

        existing_blog = self.controller.search_blog(id)
        if existing_blog is not None:
            QMessageBox.information(self, "Add New Blog", f"There is a blog already registered with ID {id}")

            return
        try:
            self.controller.create_blog(id, name, url, email)

        except Exception as e:
            QMessageBox.warning(self, "Add New Blog", f"Error adding blog: {e}")

            return

        QMessageBox.information(self, "Add New Blog", "Blog Added to the System")
        self.refresh_blog_table()


    def add_post_button_clicked(self) -> None:

        if not self.current_blog:
            QMessageBox.information(self, "Add Post", "No blog is currently selected.")
            return

        title, ok = QInputDialog.getText(self, "Add Post", "Enter the Post Title:")
        if not ok or not title.strip():
            return

        title = title.strip()

        content, ok = QInputDialog.getMultiLineText(self, "Add Post", "Enter the Post Content:")

        if not ok or not content.strip():
            return

        content = content.strip()

        try:
            self.controller.create_post(title, content)

        except Exception as e:

            QMessageBox.warning(self, "Add Post", f"Error adding post: {e}")
            return

        QMessageBox.information(self, "Add Post", "Post added successfully.")

        self.load_posts_for_current_blog()


    def remove_blog_button_clicked(self) -> None:

        #Works, but need to figure out how to refresh main window
        id, ok = QInputDialog.getInt(self, "Remove a Blog", "Enter the Blog ID:")
        try:
            self.controller.delete_blog(id)

        except:
            QMessageBox.warning(self, "Delete Failed", "Could not delete blog.")

        self.refresh_blog_table()


    def search_by_id_clicked(self) -> None:

        #Get input ID and search for the blog
        self._blogs_cache = []
        key, ok = QInputDialog.getInt(self,"Search by ID", "Enter blog ID")
        try:
            blog = self.controller.search_blog(key)
        except:
            blog = None

        #Set table to show only searched blog
        self._blogs_cache.append(blog)
        model = QStandardItemModel()

        if not blog:

            model.setColumnCount(1)
            model.setHorizontalHeaderLabels(["Blogs"])
            item = QStandardItem("No Blog with this ID")
            item.setEditable(False)
            model.appendRow(item)

        else:
            model.setColumnCount(4)
            model.setHorizontalHeaderLabels(["ID", "Name", "URL", "Email"])

            row_items = [QStandardItem(str(blog.id)), QStandardItem(str(blog.name)), QStandardItem(str(blog.url)), QStandardItem(str(blog.email))]
            for item in row_items:

                item.setEditable(False)

            model.appendRow(row_items)

        self.blog_table_view.setModel(model)
        self.blog_table_view.resizeColumnsToContents()
        self.button_back.show()


    def button_search_blog_name_clicked(self) -> None:

        name, ok = QInputDialog.getText(self, "Search by Name", "Enter blog name")
        retrieved = self.controller.retrieve_blogs(name)
        self._blogs_cache = retrieved

        model = QStandardItemModel()

        #If li empty, Do the no blogs message
        if len(retrieved) == 0:
            model.setColumnCount(1)
            model.setHorizontalHeaderLabels(["Blogs"])
            item = QStandardItem("No Blogs with this name")
            item.setEditable(False)
            model.appendRow(item)

        #otherwise, set row items one blog at a time
        else:
            model.setColumnCount(4)
            model.setHorizontalHeaderLabels(["ID", "Name", "URL", "Email"])

            for blog in retrieved:

                row_items = [QStandardItem(str(blog.id)), QStandardItem(str(blog.name)), QStandardItem(str(blog.url)), QStandardItem(str(blog.email))]
                for item in row_items:

                    item.setEditable(False)

                model.appendRow(row_items)

        self.blog_table_view.setModel(model)
        self.blog_table_view.resizeColumnsToContents()
        self.button_back.show()


    def button_change_blog_clicked(self) -> None:

        id, ok = QInputDialog.getInt(self, "Update Blog Information", "Enter ID of Blog being changed:")
        self.current_blog = self.controller.search_blog(id)

        if self.current_blog is None:
            QMessageBox.warning(self, "Cannot Update", "No Blog found with this ID")
            return

        self.menu_widget.hide()
        self.update_blog_widget.show()

        self.text_blog_id.setText(str(self.current_blog.id))
        self.text_blog_name.setText(self.current_blog.name)
        self.text_blog_url.setText(self.current_blog.url)
        self.text_blog_email.setText(self.current_blog.email)


    def change_blog_enter_clicked(self) -> None:

        id = int(self.text_blog_id.text())
        name = self.text_blog_name.text()
        url = self.text_blog_url.text()
        email = self.text_blog_email.text()
        self.controller.update_blog(self.current_blog.id, id, name, url, email)

        QMessageBox.information(self, "Blog updated", "Blog updated successfully")

        self.update_blog_widget.hide()
        self.menu_widget.show()
        self.refresh_blog_table()


    def change_blog_cancel_clicked(self) -> None:

        self.update_blog_widget.hide()
        self.menu_widget.show()
        self.refresh_blog_table


    def remove_post_button_clicked(self) -> None:

        if not self.current_blog:

            QMessageBox.information(self, "Delete Post", "No blog is currently selected.")
            return

        post_id, ok = QInputDialog.getInt(self, "Delete Post", "Enter the Post ID:")

        if not ok:
            return

        try:
            posts = self.controller.list_posts()

        except Exception:
            posts = []

        matching_post = None

        for post in posts:

            if post.code == post_id:
                matching_post = post
                break

        if matching_post is None:

            QMessageBox.information(self, "Delete Post", f"No Post with the ID {post_id}")
            return

        try:
            self.controller.delete_post(post_id)

        except Exception as e:
            QMessageBox.warning(self, "Delete Post", f"Error Deleting Post: {e}")
            return

        QMessageBox.information(self, "Delete Post", "Post Deleted Successfully.")

        self.load_posts_for_current_blog()


def main():

    app = QApplication(sys.argv)


    app.setStyleSheet("""
        QWidget {
            background-color: #f5f0f8;
            color: #2e1f47;
            font-size: 14px;
            font-family: 'Georgia';
        }

        QPushButton {
            background-color: #d8c9e8;
            border: 1px solid #b8a6d1;
            padding: 6px;
            border-radius: 4px;
            font-family: 'Georgia';
        }

        QPushButton:hover {
            background-color: #cdbbe3;
        }

        QLineEdit {
            background-color: #ffffff;
            border: 1px solid #b8a6d1;
            padding: 4px;
            border-radius: 4px;
            font-family: 'Georgia';
        }

        QPlainTextEdit, QTableView {
            background-color: #ffffff;
            border: 1px solid #b8a6d1;
            font-family: 'Georgia';
        }

        QHeaderView::section {
            background-color: #d8c9e8;
            color: #2e1f47;
            font-family: 'Georgia';
            font-size: 14px;
            border: 1px solid #b8a6d1;
            padding: 4px;
        }
    """)


    window = BloggingGUI()
    window.show()
    app.exec()

if __name__ == '__main__':
    main()
