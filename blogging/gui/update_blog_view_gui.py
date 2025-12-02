from PyQt6.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from PyQt6.QtCore import pyqtSignal


class UpdateBlogWidgetGUI(QWidget):

    #signal emitted when blog update process completes
    update_finished = pyqtSignal()

    #Purpose: initalize the blog update form; Parameters: controller(Controller) - controller instance used to update blog data, parent - Parent widget in the Qt hierarcy (default None)
    def __init__(self, controller, parent = None):

        super().__init__(parent)

        self.controller = controller #controller for update operations
        self.current_blog = None #blog currently being modified

        self._build_ui() #build all widgets and connect signals


    #Purpose: construct and arrange all widgets for the Blog Update Screen
    def _build_ui(self) -> None:

        #two-column layout, labels on left and input fields on right
        layout = QHBoxLayout(self)
        labels_layout = QVBoxLayout()
        inputs_layout = QVBoxLayout()
        #ID Field
        labels_layout.addWidget(QLabel("ID:"))
        self.text_blog_id = QLineEdit()
        inputs_layout.addWidget(self.text_blog_id)
        #Name Field
        labels_layout.addWidget(QLabel("Name:"))
        self.text_blog_name = QLineEdit()
        inputs_layout.addWidget(self.text_blog_name)
        #URL Field
        labels_layout.addWidget(QLabel("URL:"))
        self.text_blog_url = QLineEdit()
        inputs_layout.addWidget(self.text_blog_url)
        #Email Field
        labels_layout.addWidget(QLabel("Email:"))
        self.text_blog_email = QLineEdit()
        inputs_layout.addWidget(self.text_blog_email)
        #action buttons
        self.change_blog_enter = QPushButton("Enter")
        self.change_blog_cancel = QPushButton("Cancel")

        labels_layout.addWidget(self.change_blog_enter)
        inputs_layout.addWidget(self.change_blog_cancel)
        #add both columns to main layout
        layout.addLayout(labels_layout, 1)
        layout.addLayout(inputs_layout, 2)
        #connect buttons to handlers
        self.change_blog_enter.clicked.connect(self.change_blog_enter_clicked)
        self.change_blog_cancel.clicked.connect(self.change_blog_cancel_clicked)


    #Purpose: load selected blogs data into the update form fields so the user can edit its ID, name, URL, and email; Parameters: blog(Blog) - blog object whose information is being edited
    def set_blog(self, blog) -> None:

        self.current_blog = blog #store blog being editted

        #populate input fields with existing values
        self.text_blog_id.setText(str(blog.id))
        self.text_blog_name.setText(blog.name)
        self.text_blog_url.setText(blog.url)
        self.text_blog_email.setText(blog.email)


    #Purpose: handles the confirmation of a blog update
    def change_blog_enter_clicked(self) -> None:

        #if called without blog loaded, it exits the update screen (this should not happen)
        if not self.current_blog:
            self.update_finished.emit()
            return
        #validate ID field (has to be an int)
        try:
            new_id = int(self.text_blog_id.text())

        except ValueError:
            QMessageBox.warning(self, "Update Blog", "ID must be an integer.")
            return
        #collect updated values
        name = self.text_blog_name.text()
        url = self.text_blog_url.text()
        email = self.text_blog_email.text()
        #attempt update through controller
        try:
            self.controller.update_blog(self.current_blog.id, new_id, name, url, email)

        except Exception as e:
            QMessageBox.warning(self, "Update Blog", f"Error updating blog: {e}")
            return
        #notify user and main GUI that update was successful
        QMessageBox.information(self, "Blog updated", "Blog updated successfully")
        self.update_finished.emit()


    #Purpose: cancel blog update and return to previous screen without making changes
    def change_blog_cancel_clicked(self) -> None:
        #signal parent to switch back to blog menu
        self.update_finished.emit()



