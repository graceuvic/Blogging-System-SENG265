from PyQt6.QtWidgets import (QWidget,  QVBoxLayout,QLabel, QLineEdit, QPlainTextEdit, QPushButton, QMessageBox)
from PyQt6.QtCore import pyqtSignal, Qt

class UpdatePostWidgetGUI(QWidget):
    #signal emitted when blog update process completes
    update_post_finished = pyqtSignal()

    #Purpose: initalize the blog update form; Parameters: controller(Controller) - controller instance used to update blog data, parent - Parent widget in the Qt hierarcy (default None)
    def __init__(self, controller, parent = None):

        super().__init__(parent)

        self.controller = controller #controller for update operations
        self.current_blog = None #blog currently being modified
        self.post_id = None

        self._build_ui() #build all widgets and connect signals


    #Purpose: construct and arrange all widgets for the Blog Update Screen
    def _build_ui(self) -> None:

        #two-column layout, labels on left and input fields on right
        layout = QVBoxLayout(self)        
        
        #Line and multiline edits for title and text
        layout.addWidget(QLabel("Title:"))
        self.title_edit = QLineEdit()
        layout.addWidget(self.title_edit)

        layout.addWidget(QLabel("Content:"))
        self.content_edit = QPlainTextEdit()
        layout.addWidget(self.content_edit)
        
        #action buttons
        self.change_post_enter = QPushButton("Enter")
        self.change_post_cancel = QPushButton("Cancel")
        layout.addWidget(self.change_post_enter)
        layout.addWidget(self.change_post_cancel)

        self.change_post_enter.clicked.connect(self.change_post_enter_clicked)
        self.change_post_cancel.clicked.connect(self.change_post_cancel_clicked)

    #Purpose: Set current blog so that we can access the post we want to change
    def set_blog_post(self, blog, id) -> None:

        self.current_blog = blog
        self.post_id = id

        #Set text in boxes
        post = self.current_blog.search_post(self.post_id)
        self.title_edit.setText(post.title)
        self.content_edit.setPlainText(post.text)

    #Purpose: handles the confirmation of a blog update
    def change_post_enter_clicked(self) -> None:

        #if called without blog loaded, it exits the update screen (this should not happen)
        if not self.current_blog:
            self.update_post_finished.emit()
            return
        
        updated_title = self.title_edit.text()
        updated_text = self.content_edit.toPlainText()

        try:
            self.current_blog.update_post(self.post_id, updated_title, updated_text)

        except Exception as e:
            QMessageBox.warning(self, "Update Post", f"Error updating post: {e}")
            return
        
        #notify user and main GUI that update was successful
        QMessageBox.information(self, "Post updated", "Post updated successfully")
        self.update_post_finished.emit()


    #Purpose: cancel blog update and return to previous screen without making changes
    def change_post_cancel_clicked(self) -> None:
        #signal parent to switch back to blog menu
        self.update_post_finished.emit()