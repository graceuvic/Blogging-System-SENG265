from PyQt6.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPlainTextEdit, QPushButton, QInputDialog, QMessageBox)
from PyQt6.QtCore import pyqtSignal


class PostMenuWidgetGUI(QWidget):

    finish_editing = pyqtSignal()


    def __init__(self, controller, parent=None):

        super().__init__(parent)
        self.controller = controller
        self.current_blog = None
        self._build_ui()


    def _build_ui(self) -> None:

        layout = QHBoxLayout(self)

        posts_layout = QVBoxLayout()
        self.posts_label = QLabel("Posts for Selected Blog")
        self.posts_plain_text = QPlainTextEdit()
        self.posts_plain_text.setReadOnly(True)
        posts_layout.addWidget(self.posts_label)
        posts_layout.addWidget(self.posts_plain_text)

        buttons_layout = QVBoxLayout()
        self.button_add_post = QPushButton("Add Post")
        self.button_retrieve_posts = QPushButton("Search Posts by Content")
        self.button_change_post = QPushButton("Change Post")
        self.button_remove_post = QPushButton("Delete Post")
        self.button_finish_edit = QPushButton("Finish Editing Blog")

        buttons_layout.addWidget(self.button_add_post)
        buttons_layout.addWidget(self.button_retrieve_posts)  # not implemented yet
        buttons_layout.addWidget(self.button_change_post)      # not implemented yet
        buttons_layout.addWidget(self.button_remove_post)
        buttons_layout.addWidget(self.button_finish_edit)
        buttons_layout.addStretch()

        layout.addLayout(posts_layout)
        layout.addLayout(buttons_layout)

        # connections
        self.button_add_post.clicked.connect(self.add_post_button_clicked)
        self.button_remove_post.clicked.connect(self.remove_post_button_clicked)
        self.button_finish_edit.clicked.connect(self.finish_editing_blog_clicked)


    def set_blog(self, blog) -> None:

        self.current_blog = blog
        self.load_posts_for_current_blog()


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


    def add_post_button_clicked(self) -> None:

        if not self.current_blog:
            QMessageBox.information(self, "Add Post", "No blog is currently selected.")
            return

        title, ok = QInputDialog.getText(self, "Add Post", "Enter the Post Title:")

        if not ok or not title.strip():
            return

        content, ok = QInputDialog.getMultiLineText(self, "Add Post", "Enter the Post Content:")

        if not ok or not content.strip():
            return

        try:
            self.controller.create_post(title.strip(), content.strip())

        except Exception as e:
            QMessageBox.warning(self, "Add Post", f"Error adding post: {e}")
            return

        QMessageBox.information(self, "Add Post", "Post added successfully.")
        self.load_posts_for_current_blog()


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

        exists = False

        for post in posts:

            if int(post.code) == int(post_id):
                exists = True
                break

        if not exists:
            QMessageBox.warning(self, "Delete Post", f"No Post with ID {post_id}")
            return

        try:
            self.controller.delete_post(post_id)

        except Exception as e:
            QMessageBox.warning(self, "Delete Post", f"Error deleting post: {e}")
            return

        QMessageBox.information(self, "Delete Post", f"Post ID {post_id} deleted successfully.")
        self.load_posts_for_current_blog()


    def finish_editing_blog_clicked(self) -> None:

        try:
            self.controller.unset_current_blog()

        except Exception:
            pass

        self.current_blog = None
        self.finish_editing.emit()
