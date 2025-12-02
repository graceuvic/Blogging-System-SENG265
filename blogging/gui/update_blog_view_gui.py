from PyQt6.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from PyQt6.QtCore import pyqtSignal


class UpdateBlogWidgetGUI(QWidget):

    update_finished = pyqtSignal()


    def __init__(self, controller, parent=None):

        super().__init__(parent)
        self.controller = controller
        self.current_blog = None
        self._build_ui()


    def _build_ui(self) -> None:

        layout = QHBoxLayout(self)
        labels_layout = QVBoxLayout()
        inputs_layout = QVBoxLayout()

        labels_layout.addWidget(QLabel("ID:"))
        self.text_blog_id = QLineEdit()
        inputs_layout.addWidget(self.text_blog_id)

        labels_layout.addWidget(QLabel("Name:"))
        self.text_blog_name = QLineEdit()
        inputs_layout.addWidget(self.text_blog_name)

        labels_layout.addWidget(QLabel("URL:"))
        self.text_blog_url = QLineEdit()
        inputs_layout.addWidget(self.text_blog_url)

        labels_layout.addWidget(QLabel("Email:"))
        self.text_blog_email = QLineEdit()
        inputs_layout.addWidget(self.text_blog_email)

        self.change_blog_enter = QPushButton("Enter")
        self.change_blog_cancel = QPushButton("Cancel")
        labels_layout.addWidget(self.change_blog_enter)
        inputs_layout.addWidget(self.change_blog_cancel)

        layout.addLayout(labels_layout, 1)
        layout.addLayout(inputs_layout, 2)

        self.change_blog_enter.clicked.connect(self.change_blog_enter_clicked)
        self.change_blog_cancel.clicked.connect(self.change_blog_cancel_clicked)


    def set_blog(self, blog) -> None:

        self.current_blog = blog
        self.text_blog_id.setText(str(blog.id))
        self.text_blog_name.setText(blog.name)
        self.text_blog_url.setText(blog.url)
        self.text_blog_email.setText(blog.email)


    def change_blog_enter_clicked(self) -> None:

        if not self.current_blog:
            self.update_finished.emit()
            return

        try:
            new_id = int(self.text_blog_id.text())

        except ValueError:
            QMessageBox.warning(self, "Update Blog", "ID must be an integer.")
            return

        name = self.text_blog_name.text()
        url = self.text_blog_url.text()
        email = self.text_blog_email.text()

        try:
            self.controller.update_blog(self.current_blog.id, new_id, name, url, email)

        except Exception as e:
            QMessageBox.warning(self, "Update Blog", f"Error updating blog: {e}")
            return

        QMessageBox.information(self, "Blog updated", "Blog updated successfully")
        self.update_finished.emit()


    def change_blog_cancel_clicked(self) -> None:

        self.update_finished.emit()
