
from PyQt6.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton, QTableView, QInputDialog, QMessageBox)
from PyQt6.QtGui import QStandardItemModel, QStandardItem
from PyQt6.QtCore import pyqtSignal


class BlogMenuWidgetGUI(QWidget):

    #signal emitted when user chooses logout
    logout_requested = pyqtSignal()
    #signal emitted when user opens a blog (passes blog object)
    open_blog_requested = pyqtSignal(object)
    #signal emitted when user requests blog update (passes blog object)
    update_blog_requested = pyqtSignal(object)


    #Purpose: initalize main blog menu screen; Parameters: controller(Controller) - controller instance used for all blog operations, parent - parent widget in the Qt hierarchy (default None)
    def __init__(self, controller, parent = None):

        super().__init__(parent)

        self.controller = controller #access point for blog CRUD operations
        self._blogs_cache = [] #stores blogs currently shown in table

        self._build_ui() #create visual components for the menu


    #Purpose: build and initalize full Blog Menu interface
    def _build_ui(self) -> None:

        layout = QHBoxLayout(self) #Main layout, blogs on left and buttons on right
        #Blog Table
        blogs_layout = QVBoxLayout()
        blogs_label = QLabel("Blogs: Double Click and start Writing!")

        self.blog_table_view = QTableView()
        self.blog_table_view.setEditTriggers(QTableView.EditTrigger.NoEditTriggers)
        self.blog_table_view.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        self.blog_table_view.setSelectionMode(QTableView.SelectionMode.SingleSelection)

        blogs_layout.addWidget(blogs_label)
        blogs_layout.addWidget(self.blog_table_view)
        #Buttons
        buttons_layout = QVBoxLayout()
        #All menu buttons
        self.button_add_blog = QPushButton("Add New Blog")
        self.button_search_blog_id = QPushButton("Search Blog by ID")
        self.button_search_blog_name = QPushButton("Search Blogs by Name")
        self.button_change_blog = QPushButton("Change Blog Data")
        self.button_remove_blog = QPushButton("Delete Blog")
        self.button_edit_blog = QPushButton("Edit Blog")
        self.button_logout = QPushButton("Logout")
        self.button_back = QPushButton("Back")
        #Add buttons in order
        for btn in [
            self.button_add_blog,
            self.button_search_blog_id,
            self.button_search_blog_name,
            self.button_change_blog,
            self.button_remove_blog,
            self.button_edit_blog, self.button_logout,
            self.button_back,
        ]:
            buttons_layout.addWidget(btn)

        buttons_layout.addStretch() #push buttons to top for clean UI
        #add left and right layouts to main layout
        layout.addLayout(blogs_layout)
        layout.addLayout(buttons_layout)

        #connections
        self.button_add_blog.clicked.connect(self.add_blog_button_clicked)
        self.button_search_blog_id.clicked.connect(self.search_by_id_clicked)
        self.button_search_blog_name.clicked.connect(self.button_search_blog_name_clicked)
        self.button_change_blog.clicked.connect(self.button_change_blog_clicked)
        self.button_remove_blog.clicked.connect(self.remove_blog_button_clicked)
        self.button_edit_blog.clicked.connect(self.edit_blog_button_clicked)
        #logout triggers signal to Main GUI
        self.button_logout.clicked.connect(self._on_logout_clicked)
        #back resets table to full list
        self.button_back.clicked.connect(self.refresh_blog_table)
        #double-click on table opens blog for editing
        self.blog_table_view.doubleClicked.connect(self.blog_row_double_clicked)
        #back button hidden until a search result is displayed
        self.button_back.hide()


    def refresh_blog_table(self) -> None:

        model = QStandardItemModel()
        self._blogs_cache = []

        try:
            self.controller.unset_current_blog()

        except Exception:
            pass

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
                row_items = [QStandardItem(str(blog.id)), QStandardItem(blog.name), QStandardItem(blog.url), QStandardItem(blog.email)]

                for item in row_items:
                    item.setEditable(False)

                model.appendRow(row_items)

        self.blog_table_view.setModel(model)
        self.blog_table_view.resizeColumnsToContents()
        self.button_back.hide()


    def _on_logout_clicked(self) -> None:

        self.logout_requested.emit()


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
            QMessageBox.information(self, "Add New Blog", f"There is a blog already registered with ID {id}",)
            return

        try:
            self.controller.create_blog(id, name, url, email)

        except Exception as e:
            QMessageBox.warning(self, "Add New Blog", f"Error adding blog: {e}")
            return

        QMessageBox.information(self, "Add New Blog", "Blog Added to the System")
        self.refresh_blog_table()


    def remove_blog_button_clicked(self) -> None:

        id, ok = QInputDialog.getInt(self, "Remove a Blog", "Enter the Blog ID:")

        if not ok:
            return

        try:
            self.controller.delete_blog(id)

        except Exception:
            QMessageBox.warning(self, "Delete Failed", "Could not delete blog.")
            return

        QMessageBox.information(self, "Delete Blog", "Blog deleted successfully.")
        self.refresh_blog_table()


    def search_by_id_clicked(self) -> None:

        self._blogs_cache = []

        key, ok = QInputDialog.getInt(self, "Search by ID", "Enter blog ID")

        if not ok:
            return

        try:
            blog = self.controller.search_blog(key)

        except Exception:
            blog = None

        model = QStandardItemModel()

        if not blog:
            model.setColumnCount(1)
            model.setHorizontalHeaderLabels(["Blogs"])
            item = QStandardItem("No Blog with this ID")
            item.setEditable(False)
            model.appendRow(item)

        else:
            self._blogs_cache.append(blog)
            model.setColumnCount(4)
            model.setHorizontalHeaderLabels(["ID", "Name", "URL", "Email"])
            row_items = [QStandardItem(str(blog.id)), QStandardItem(blog.name), QStandardItem(blog.url), QStandardItem(blog.email)]

            for item in row_items:
                item.setEditable(False)

            model.appendRow(row_items)

        self.blog_table_view.setModel(model)
        self.blog_table_view.resizeColumnsToContents()
        self.button_back.show()


    def button_search_blog_name_clicked(self) -> None:

        name, ok = QInputDialog.getText(self, "Search by Name", "Enter blog name")

        if not ok:
            return

        try:
            retrieved = self.controller.retrieve_blogs(name)

        except Exception:
            retrieved = []

        self._blogs_cache = retrieved
        model = QStandardItemModel()

        if len(retrieved) == 0:

            model.setColumnCount(1)
            model.setHorizontalHeaderLabels(["Blogs"])
            item = QStandardItem("No Blogs with this name")
            item.setEditable(False)
            model.appendRow(item)

        else:
            model.setColumnCount(4)
            model.setHorizontalHeaderLabels(["ID", "Name", "URL", "Email"])

            for blog in retrieved:

                row_items = [QStandardItem(str(blog.id)), QStandardItem(blog.name), QStandardItem(blog.url), QStandardItem(blog.email)]

                for item in row_items:
                    item.setEditable(False)

                model.appendRow(row_items)

        self.blog_table_view.setModel(model)
        self.blog_table_view.resizeColumnsToContents()
        self.button_back.show()


    def button_change_blog_clicked(self) -> None:

        id, ok = QInputDialog.getInt(
            self, "Update Blog Information", "Enter ID of Blog being changed:"
        )

        if not ok:
            return

        blog = self.controller.search_blog(id)

        if blog is None:
            QMessageBox.warning(self, "Cannot Update", "No Blog found with this ID")
            return

        self.update_blog_requested.emit(blog)


    def blog_row_double_clicked(self, index) -> None:

        if not self._blogs_cache:
            return

        row = index.row()
        if row < 0 or row >= len(self._blogs_cache):
            return

        blog = self._blogs_cache[row]

        try:
            self.controller.set_current_blog(blog.id)

        except Exception as e:
            QMessageBox.warning(self, "Set Current Blog", f"Error: {e}")
            return

        self.open_blog_requested.emit(blog)


    def edit_blog_button_clicked(self) -> None:

        id, ok = QInputDialog.getInt(self, "Edit Blog", "Enter the Blog ID:")

        if not ok:
            return

        blog = self.controller.search_blog(id)

        if blog is None:

            QMessageBox.information(self, "Edit Blog", f"There is no blog registered with ID {id}")
            return

        try:
            self.controller.set_current_blog(id)

        except Exception as e:
            QMessageBox.warning(self, "Edit Blog", f"Error setting current blog: {e}")
            return

        self.open_blog_requested.emit(blog)
