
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


    #Purpose: refresh blog listing
    def refresh_blog_table(self) -> None:

        model = QStandardItemModel()
        self._blogs_cache = [] #reset internal cache of visible blogs

        #no blog remains selected when refreshing table
        try:
            self.controller.unset_current_blog()

        except Exception:
            pass

        #attempt to retrieve all blogs from controller
        try:
            blogs = self.controller.list_blogs()

        except Exception:
            blogs = []

        #no blogs exist? show placeholder row
        if not blogs:

            model.setColumnCount(1)
            model.setHorizontalHeaderLabels(["Blogs"])

            item = QStandardItem("No Blogs Available, try making one!")
            item.setEditable(False)
            model.appendRow(item)

        else:
            #cache the retrieved blogs for row index based access
            self._blogs_cache = blogs
            #create 4 column table: ID, Name, URL, Email
            model.setColumnCount(4)
            model.setHorizontalHeaderLabels(["ID", "Name", "URL", "Email"])

            for blog in blogs:
                #build each row of QStandardItems
                row_items = [QStandardItem(str(blog.id)), QStandardItem(blog.name), QStandardItem(blog.url), QStandardItem(blog.email)]

                #prevent user editing of table cells
                for item in row_items:
                    item.setEditable(False)

                model.appendRow(row_items)

        #apply model to the table and resize for readability
        self.blog_table_view.setModel(model)
        self.blog_table_view.resizeColumnsToContents()
        #hide back button unless a filtered search is active
        self.button_back.hide()


    #Purpose: handle the logout button action and notify main GUI that logout is requested
    def _on_logout_clicked(self) -> None:

        #emit signal so main window can process logout
        self.logout_requested.emit()


    #Purpose: add new blog to the system
    def add_blog_button_clicked(self) -> None:

        #ask user for Blog ID
        id, ok = QInputDialog.getInt(self, "Add New Blog", "Enter the Blog ID:")
        if not ok:
            return
        #ask user for Blog Name
        name, ok = QInputDialog.getText(self, "Add New Blog", "Enter the Blog Name")
        if not ok:
            return
        #ask user for Blog URL
        url, ok = QInputDialog.getText(self, "Add New Blog", "Enter the Blog URL:")
        if not ok:
            return
        #ask user for Blog Email
        email, ok = QInputDialog.getText(self, "Add New Blog", "Enter the Blog Email:")
        if not ok:
            return

        #make sure Blog ID is not already in use
        existing_blog = self.controller.search_blog(id)
        if existing_blog is not None:
            QMessageBox.information(self, "Add New Blog", f"There is a blog already registered with ID {id}",)
            return

        #attempt to create blog
        try:
            self.controller.create_blog(id, name, url, email)

        except Exception as e:
            QMessageBox.warning(self, "Add New Blog", f"Error adding blog: {e}")
            return
        #success message
        QMessageBox.information(self, "Add New Blog", "Blog Added to the System")
        #refresh table so new blog appears
        self.refresh_blog_table()


    #Purpose: delete a blog from the system by asking user for its ID
    def remove_blog_button_clicked(self) -> None:

        #ask user for the ID of blog to delete
        id, ok = QInputDialog.getInt(self, "Remove a Blog", "Enter the Blog ID:")

        if not ok: #user cancelled
            return

        #attempt to delete blog in the controller
        try:
            self.controller.delete_blog(id)

        except Exception:
            #blog not found, or deletion failed
            QMessageBox.warning(self, "Delete Failed", "Could not delete blog.")
            return

        #success message
        QMessageBox.information(self, "Delete Blog", "Blog deleted successfully.")
        #refresh table so change is immediately visible
        self.refresh_blog_table()


    #Purpose: search for a blog by its ID and update table to show that blog only
    def search_by_id_clicked(self) -> None:

        #clear cache because table will display only research result
        self._blogs_cache = []

        #ask user for blog ID to search
        key, ok = QInputDialog.getInt(self, "Search by ID", "Enter blog ID")
        if not ok: #user cancelled
            return

        #attempt to retrieve blog with given ID
        try:
            blog = self.controller.search_blog(key)

        except Exception:
            blog = None

        #build a new table model for displaying search result
        model = QStandardItemModel()

        #no blog found, display placeholder row
        if not blog:

            model.setColumnCount(1)
            model.setHorizontalHeaderLabels(["Blogs"])
            item = QStandardItem("No Blog with this ID")
            item.setEditable(False)
            model.appendRow(item)
        #blog found, display its data in a row
        else:
            self._blogs_cache.append(blog)

            model.setColumnCount(4)
            model.setHorizontalHeaderLabels(["ID", "Name", "URL", "Email"])

            row_items = [QStandardItem(str(blog.id)), QStandardItem(blog.name), QStandardItem(blog.url), QStandardItem(blog.email)]

            #make sure the row is not editable
            for item in row_items:
                item.setEditable(False)

            model.appendRow(row_items)
        #display newly built model in table
        self.blog_table_view.setModel(model)
        self.blog_table_view.resizeColumnsToContents()
        #show back button so user can return to full blog list
        self.button_back.show()


    #Purpose: search for all blogs whose names match user given str
    def button_search_blog_name_clicked(self) -> None:

        #ask user for blog name they want searched
        name, ok = QInputDialog.getText(self, "Search by Name", "Enter blog name")
        if not ok: #user cancelled
            return

        #attempt to retrieve blogs with matching names
        try:
            retrieved = self.controller.retrieve_blogs(name)

        except Exception:
            retrieved = []

        #cache retrieved list so double-click works correctly
        self._blogs_cache = retrieved
        #create new table model for results
        model = QStandardItemModel()

        #no blogs found, show placeholder message
        if len(retrieved) == 0:

            model.setColumnCount(1)
            model.setHorizontalHeaderLabels(["Blogs"])
            item = QStandardItem("No Blogs with this name")

            item.setEditable(False)
            model.appendRow(item)
        #one or more blogs found, display each in a row
        else:
            model.setColumnCount(4)
            model.setHorizontalHeaderLabels(["ID", "Name", "URL", "Email"])

            for blog in retrieved:

                row_items = [QStandardItem(str(blog.id)), QStandardItem(blog.name), QStandardItem(blog.url), QStandardItem(blog.email)]

                #prevent editing table contents
                for item in row_items:
                    item.setEditable(False)

                model.appendRow(row_items)

        #apply model to table
        self.blog_table_view.setModel(model)
        self.blog_table_view.resizeColumnsToContents()
        #show back button to return to full list
        self.button_back.show()


    #Purpose: allow user to select a blog to update by entering its ID
    def button_change_blog_clicked(self) -> None:

        #prompt user for ID of blog they want to edit
        id, ok = QInputDialog.getInt(self, "Update Blog Information", "Enter ID of Blog being changed:")
        if not ok: #user cancelled
            return

        #search for blog with given ID
        blog = self.controller.search_blog(id)

        #if no blog exists with ID, notify user
        if blog is None:
            QMessageBox.warning(self, "Cannot Update", "No Blog found with this ID")
            return

        #emit signal to main window to open update-blog page
        self.update_blog_requested.emit(blog)


    #Purpose: handle when user double-clicks a blog in the table; Parameters: index - table index representing the row that was double clicked
    def blog_row_double_clicked(self, index) -> None:

        #if cache is empty, nothing to select
        if not self._blogs_cache:
            return

        row = index.row()
        #checks if row is valid
        if row < 0 or row >= len(self._blogs_cache):
            return
        #retrieve selected blog object
        blog = self._blogs_cache[row]

        #attempt to set current blog in controller
        try:
            self.controller.set_current_blog(blog.id)

        except Exception as e:
            QMessageBox.warning(self, "Set Current Blog", f"Error: {e}")
            return

        #signal main GUI to open post menu screen for current blog
        self.open_blog_requested.emit(blog)


    #Purpose: allows user to edit a blog by entering its ID manually
    def edit_blog_button_clicked(self) -> None:

        #ask user to enter blog ID they want to edit
        id, ok = QInputDialog.getInt(self, "Edit Blog", "Enter the Blog ID:")
        if not ok: #user cancelled
            return

        #search for blog with given ID
        blog = self.controller.search_blog(id)
        #if no blog was found, inform user
        if blog is None:

            QMessageBox.information(self, "Edit Blog", f"There is no blog registered with ID {id}")
            return

        #try to set this blog as current
        try:
            self.controller.set_current_blog(id)

        except Exception as e:
            QMessageBox.warning(self, "Edit Blog", f"Error setting current blog: {e}")
            return

        #emit signal telling main GUI to open blog editing screen
        self.open_blog_requested.emit(blog)


