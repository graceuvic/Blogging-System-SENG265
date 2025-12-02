from PyQt6.QtWidgets import (QWidget, QHBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QApplication)

from PyQt6.QtCore import pyqtSignal


class LoginWidgetGUI(QWidget):

    login_successful = pyqtSignal()


    def __init__(self, controller, parent = None):

        super().__init__(parent)
        self.controller = controller
        self._build_ui()


    def _build_ui(self) -> None:

        layout = QHBoxLayout(self)

        label_username = QLabel("Username")
        self.text_username = QLineEdit()

        label_password = QLabel("Password")
        self.text_password = QLineEdit()
        self.text_password.setEchoMode(QLineEdit.EchoMode.Password)

        self.button_login = QPushButton("Login")
        self.button_quit = QPushButton("Quit")

        layout.addWidget(label_username)
        layout.addWidget(self.text_username)
        layout.addWidget(label_password)
        layout.addWidget(self.text_password)
        layout.addWidget(self.button_login)
        layout.addWidget(self.button_quit)

        self.button_login.clicked.connect(self.login_button_clicked)
        self.button_quit.clicked.connect(self.quit_button_clicked)


    def login_button_clicked(self) -> None:

        username = self.text_username.text().strip()
        password = self.text_password.text().strip()

        try:
            success = self.controller.login(username, password)

        except Exception:
            success = False

        if success:

            QMessageBox.information(self, "Login", "Login successful.")
            self.login_successful.emit()

        else:

            QMessageBox.warning(self, "Login Failed", "Invalid Username or Password")
            self.text_username.clear()
            self.text_password.clear()


    def quit_button_clicked(self) -> None:

        QApplication.quit()


    def clear_fields(self) -> None:

        self.text_username.clear()
        self.text_password.clear()
