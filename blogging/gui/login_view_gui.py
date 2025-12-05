
from PyQt6.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QApplication)

from PyQt6.QtCore import Qt, pyqtSignal


class LoginWidgetGUI(QWidget):

    #signal emitted when login suceeds so main window can switch screens
    login_successful = pyqtSignal()

    #Purpose: initalize login screen widget, stores controller reference and builds login UI elements for username/password entry; Parameters: controller(Controller) - main application controller used to validate login, parent - parent widget in Qt hierarchy (default None)
    def __init__(self, controller, parent = None):

        super().__init__(parent)
        #store controller to access login() and other operations
        self.controller = controller
        #build and arrange login UI widgets
        self._build_ui()


    #Purpose: construct and arrange widgets for login screen, including username/password input fields and Login/Quit buttons, also connects button signals to their slots
    def _build_ui(self) -> None:

        #create main vertical layout and center its contents
        outer_layout = QVBoxLayout(self)
        outer_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        #container widget used for applying decorative border via stylesheet
        container = QWidget()
        container.setObjectName("loginContainer")

        #layout inside the styled container
        form_layout = QVBoxLayout(container)
        form_layout.setSpacing(15)

        #username row label + input field
        row_user = QHBoxLayout()
        row_user.addWidget(QLabel("Username"))
        self.text_username = QLineEdit()
        row_user.addWidget(self.text_username)

        #password row label + masked password input field
        row_pass = QHBoxLayout()
        row_pass.addWidget(QLabel("Password"))
        self.text_password = QLineEdit()
        self.text_password.setEchoMode(QLineEdit.EchoMode.Password) #hides the password input
        row_pass.addWidget(self.text_password)

        #Login and Quit action buttons
        button_row = QHBoxLayout()
        self.button_login = QPushButton("Login")
        self.button_quit = QPushButton("Quit")
        button_row.addWidget(self.button_login)
        button_row.addWidget(self.button_quit)

        #add all sub-rows to containers form layout
        form_layout.addLayout(row_user)
        form_layout.addLayout(row_pass)
        form_layout.addLayout(button_row)
        #add styled container into centered outer layout
        outer_layout.addWidget(container)

        #connect button clicks to their handlers
        self.button_login.clicked.connect(self.login_button_clicked)
        self.button_quit.clicked.connect(self.quit_button_clicked)


    #Purpose: handle login button click
    def login_button_clicked(self) -> None:

        #get trimmed username and password from input fields
        username = self.text_username.text().strip()
        password = self.text_password.text().strip()
        #try controller login, catch errors like missing user file
        try:
            success = self.controller.login(username, password)

        except Exception:
            success = False

        if success:
            #inform user and emit signal so parent window can switch screens
            QMessageBox.information(self, "Login", "Login successful.")
            self.login_successful.emit()

        else:
            #failed login, shows message and resets fields
            QMessageBox.warning(self, "Login Failed", "Invalid Username or Password")
            self.text_username.clear()
            self.text_password.clear()


    #Purpose: close the entire application when Quit button is clicked
    def quit_button_clicked(self) -> None:

        QApplication.quit()


    #Purpose: clear both the username and password input fields, used when logging out or resetting the login screen
    def clear_fields(self) -> None:

        self.text_username.clear()
        self.text_password.clear()


