import sys
from blogging.configuration import Configuration
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow

class BloggingGUI(QMainWindow):

    def __init__(self):

        #Given code section
        super().__init__()
        # set autosave to True to ensure persistence is working
        self.configuration = Configuration()
        self.configuration.__class__.autosave = True
        # Continue here with your code!

        self.controller = Controller()

        self.setWindowTitle("Blogging System")

        self._logged_in = False

        self._init_ui()


    def _init_ui(self) -> None: #setting up the login UI and main layout

        login_layout = QHBoxLayout()

        label_username = QLabel("Username")
        self.text_username = QLineEdit()

        label_password = QLabel("Password")
        self.text_password = QLineEdit()
        self.text_password.setEchoMode(QLineEdit.EchoMode.Password)

        self.button_login = QPushButton("Login")
        self.button_logout = QPushButton("Logout")
        self.button_layout.setEnabled(False)

        login_layout.addWidget(label_username)
        login_layout.addWidget(self.text_username)
        login_layout.addWidget(label_password)
        login_layout.addWidget(self.text_password)
        login_layout.addWidget(self.button_login)
        login_layout.addWidget(self.button_logout)

#MAIN LAYOUT

        #TODO: add blog/post widgets below
            #main_layout.addWidget(self.blog_table_view)
            #main_layout.addWidget(self.posts_plain_text)

        central = QWidget()
        central.setLayout(main_layout)
        self.setCentralWidget(central)

        self.button_login.clicked.connect(self.login_button_clicked)
        self.button_logout.clicked.connect(self.logout_button_clicked)

        self.set_blog_post_widgets_enabled(False)


    def set_blog_post_widgets_enabled(self, enabled: bool) -> None:

        pass


    def login_button_clicked(self) -> None:



    def logout_button_clicked(self) -> None:


def main():
    app = QApplication(sys.argv)
    window = BloggingGUI()
    window.show()
    app.exec()

if __name__ == '__main__':
    main()
