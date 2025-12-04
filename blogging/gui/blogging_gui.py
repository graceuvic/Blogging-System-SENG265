import sys

from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget, QMessageBox

from blogging.configuration import Configuration
from blogging.controller import Controller

from blogging.gui.login_view_gui import LoginWidgetGUI
from blogging.gui.blog_menu_view_gui import BlogMenuWidgetGUI
from blogging.gui.post_menu_view_gui import PostMenuWidgetGUI
from blogging.gui.update_blog_view_gui import UpdateBlogWidgetGUI
from blogging.gui.update_post_view_gui import UpdatePostWidgetGUI


class BloggingGUI(QMainWindow):

    #Purpose: initalize the BloggingGUI main window by config persistence, creating controller, setting the windows properties, and building all GUI components
    def __init__(self):

        super().__init__() #initalize QMainWindow parent class

        #autosave turned ON
        self.configuration = Configuration()
        self.configuration.__class__.autosave = True
        #controller handles login, blogs, and posts
        self.controller = Controller()
        #window title for the main GUI window
        self.setWindowTitle("Blogging System")
        #build login screen, menu screen, and post-editing screen
        self._build_ui()

        self.center_on_screen()



    #Purpose: center the main application window on users screen
    def center_on_screen(self) -> None:

        #get available geometry (usable area of the screen) of the monitor
        screen = self.screen().availableGeometry()
        #get windows current frame geometry (size + position)
        window = self.frameGeometry()
        #move center of windows frame to center of the screen
        window.moveCenter(screen.center())
        #reposition window so its top-left corner matches the adjusted frame
        self.move(window.topLeft())



    #Purpose: construct and initalize all GUI screens, each one is put inside a QStackedWidget
    def _build_ui(self) -> None:

        #stack manage switching between independent GUI screens
        self.stacked = QStackedWidget()
        self.setCentralWidget(self.stacked)

        #initalize all screens
        self.login_view_gui = LoginWidgetGUI(self.controller)
        self.blog_menu_view_gui = BlogMenuWidgetGUI(self.controller)
        self.post_menu_view_gui = PostMenuWidgetGUI(self.controller)
        self.update_blog_view_gui = UpdateBlogWidgetGUI(self.controller)
        self.update_post_view_gui = UpdatePostWidgetGUI(self.controller)

        #add screens to stacked widget
        self.stacked.addWidget(self.login_view_gui) #index 0
        self.stacked.addWidget(self.blog_menu_view_gui) #index 1
        self.stacked.addWidget(self.post_menu_view_gui) #index 2
        self.stacked.addWidget(self.update_blog_view_gui) #index 3
        self.stacked.addWidget(self.update_post_view_gui) #index 4

        #login screen to Blog menu screen
        self.login_view_gui.login_successful.connect(self.on_login_successful)

        #Blog menu signals
        self.blog_menu_view_gui.logout_requested.connect(self.on_logout_requested)
        self.blog_menu_view_gui.open_blog_requested.connect(self.on_open_blog_requested)
        self.blog_menu_view_gui.update_blog_requested.connect(self.on_update_blog_requested)
        self.post_menu_view_gui.update_post_requested.connect(self.on_update_post_requested)

        #Post menu to return to blog menu
        self.post_menu_view_gui.finish_editing.connect(self.on_finish_editing_blog)
        #update blog screen to return to blog menu
        self.update_blog_view_gui.update_finished.connect(self.on_update_finished)
        #update post screen to return to post menu
        self.update_post_view_gui.update_post_finished.connect(self.on_update_post_finished)
        #start the GUI at the login screen
        self.stacked.setCurrentWidget(self.login_view_gui)


    #Purpose: handle switch after a successful login, refresh list of blogs and changes display to main blog menu
    def on_login_successful(self) -> None:

        #ensure blog list is up to date when entering menu
        self.blog_menu_view_gui.refresh_blog_table()
        #move from login screen to main blog menu
        self.stacked.setCurrentWidget(self.blog_menu_view_gui)


    #Purpose: handle full logout from the system, makes sure the controller logs out, clears current blog selection, informs user, then returns interface to login screen
    def on_logout_requested(self) -> None:

        #attempt controller-level logout
        try:
            self.controller.logout()

        except Exception:
            pass
        #clear selected blog (if any)
        try:
            self.controller.unset_current_blog()

        except Exception:
            pass
        #notify user
        QMessageBox.information(self, "Logout", "You have been logged out.")
        #reset login fields and return to login screen
        self.login_view_gui.clear_fields()
        self.stacked.setCurrentWidget(self.login_view_gui)


    #Purpose: handle nav from blog menu to post menu for selected blog, passes blog object to post editor screen and changes the display widget; Returns: blog(Blog) - the blog that user has selected
    def on_open_blog_requested(self, blog) -> None:

        #load selected blog into post menu screen
        self.post_menu_view_gui.set_blog(blog)
        #switch to post management screen
        self.stacked.setCurrentWidget(self.post_menu_view_gui)


    #Purpose: handle nav back from post editing screen to main blog menu, refreshes blog list to show any changes made
    def on_finish_editing_blog(self) -> None:

        #refresh blog list after possible updates
        self.blog_menu_view_gui.refresh_blog_table()
        #switch back to main blog menu
        self.stacked.setCurrentWidget(self.blog_menu_view_gui)


    #Purpose: nav to blog update screen for selected blog, passes blog object to the update view so that its fields can be loaded for editing; Parameters: blog(Blog) - the blog whose details user wants to update
    def on_update_blog_requested(self, blog) -> None:

        #load blog into the update form
        self.update_blog_view_gui.set_blog(blog)
        #switch to blog update screen
        self.stacked.setCurrentWidget(self.update_blog_view_gui)


    #Purpose: handle changes after a blog has been updated, refreshes blog list to show updated values and returns the user to main blog menu screen
    def on_update_finished(self) -> None:

        #refresh blog list to reflect changes
        self.blog_menu_view_gui.refresh_blog_table()
        #return to blog menu
        self.stacked.setCurrentWidget(self.blog_menu_view_gui)


    #Purpose: Navigate from post menu to post-update screen when user wants to modify a post; Parameters: blog(Blog) - blog object containing post to update, id(int) - ID/code of post the user wants to update
    def on_update_post_requested(self, blog, id) -> None:

        #load blog + post into update-post view so it can display the fields
        self.update_post_view_gui.set_blog_post(blog, id)
        #switch stacked widget to show update-post screen
        self.stacked.setCurrentWidget(self.update_post_view_gui)


    #Purpose: handle transition back to post menu after update-post screen signals post editing as complete
    def on_update_post_finished(self) -> None:

        #go back to post menu screen
        self.stacked.setCurrentWidget(self.post_menu_view_gui)
        #refresh displayed posts so user sees updated content
        self.post_menu_view_gui.load_posts_for_current_blog()


def main():

    app = QApplication(sys.argv)

    # Georgia + purple styling

    app.setStyleSheet("""

        QWidget {

            background-color: #f7f1fb;
            color: #4a3a67;

            font-family: Georgia;
            font-size: 15px;
        }

        #loginContainer {

            background-color: #ffffff;
            border-radius: 20px;
            padding: 30px 40px;
            border: 2px solid #d5c4ec;

            box-shadow: 0px 4px 20px rgba(150, 120, 180, 0.25);

        }

        QLineEdit {

            background-color: #ffffff;
            border: 2px solid #d7c9ea;
            padding: 8px;
            border-radius: 15px;
            selection-background-color: #e8d9f8;
        }

        QLineEdit:focus {

            border: 2px solid #bba0dd;
            background-color: #fbf7ff;
        }

        QPushButton {

            background-color: #e7d8f6;
            border: 1px solid #c8b2e3;
            padding: 8px 14px;
            border-radius: 18px;
            font-size: 15px;
            font-family: Georgia;
        }

        QPushButton:hover {

            background-color: #d9c6f0;
        }

        QPushButton:pressed {

            background-color: #cdb8e8;
        }

        QLabel {

            font-size: 16px;
            font-weight: bold;
            padding-right: 5px;
            color: #5a4b7a;

        }
    """)

    window = BloggingGUI()
    window.show()
    app.exec()


if __name__ == '__main__':
    main()
