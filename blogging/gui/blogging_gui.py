import sys

from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget, QMessageBox

from blogging.configuration import Configuration
from blogging.controller import Controller

from blogging.gui.login_view_gui import LoginWidgetGUI
from blogging.gui.blog_menu_view_gui import BlogMenuWidgetGUI
from blogging.gui.post_menu_view_gui import PostMenuWidgetGUI
from blogging.gui.update_blog_view_gui import UpdateBlogWidgetGUI


class BloggingGUI(QMainWindow):

    def __init__(self):

        super().__init__()

        # autosave ON
        self.configuration = Configuration()
        self.configuration.__class__.autosave = True

        self.controller = Controller()
        self.setWindowTitle("Blogging System")

        self._build_ui()


    def _build_ui(self) -> None:

        self.stacked = QStackedWidget()
        self.setCentralWidget(self.stacked)

        #create screens
        self.login_view_gui = LoginWidgetGUI(self.controller)
        self.blog_menu_view_gui = BlogMenuWidgetGUI(self.controller)
        self.post_menu_view_gui = PostMenuWidgetGUI(self.controller)
        self.update_blog_view_gui = UpdateBlogWidgetGUI(self.controller)

        #add to stack
        self.stacked.addWidget(self.login_view_gui) #index 0
        self.stacked.addWidget(self.blog_menu_view_gui) #index 1
        self.stacked.addWidget(self.post_menu_view_gui) #index 2
        self.stacked.addWidget(self.update_blog_view_gui) #index 3

        #connect navigation signals
        self.login_view_gui.login_successful.connect(self.on_login_successful)

        self.blog_menu_view_gui.logout_requested.connect(self.on_logout_requested)
        self.blog_menu_view_gui.open_blog_requested.connect(self.on_open_blog_requested)
        self.blog_menu_view_gui.update_blog_requested.connect(self.on_update_blog_requested)

        self.post_menu_view_gui.finish_editing.connect(self.on_finish_editing_blog)

        self.update_blog_view_gui.update_finished.connect(self.on_update_finished)

        self.stacked.setCurrentWidget(self.login_view_gui)


    def on_login_successful(self) -> None:

        self.blog_menu_view_gui.refresh_blog_table()
        self.stacked.setCurrentWidget(self.blog_menu_view_gui)


    def on_logout_requested(self) -> None:

        try:
            self.controller.logout()

        except Exception:
            pass

        try:
            self.controller.unset_current_blog()

        except Exception:
            pass

        QMessageBox.information(self, "Logout", "You have been logged out.")

        self.login_view_gui.clear_fields()
        self.stacked.setCurrentWidget(self.login_view_gui)


    def on_open_blog_requested(self, blog) -> None:

        self.post_menu_view_gui.set_blog(blog)
        self.stacked.setCurrentWidget(self.post_menu_view_gui)


    def on_finish_editing_blog(self) -> None:

        self.blog_menu_view_gui.refresh_blog_table()
        self.stacked.setCurrentWidget(self.blog_menu_view_gui)


    def on_update_blog_requested(self, blog) -> None:

        self.update_blog_view_gui.set_blog(blog)
        self.stacked.setCurrentWidget(self.update_blog_view_gui)


    def on_update_finished(self) -> None:

        self.blog_menu_view_gui.refresh_blog_table()
        self.stacked.setCurrentWidget(self.blog_menu_view_gui)


def main():
    app = QApplication(sys.argv)

    # Georgia + muted purple styling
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
