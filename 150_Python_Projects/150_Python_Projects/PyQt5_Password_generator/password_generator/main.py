from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QLineEdit, QMessageBox
from PyQt5 import QtGui
import sys
import random_pass as rp
import logging

# Setup logging to file
logging.basicConfig(filename="passwords.txt", format="%(message)s", level=logging.INFO)

# Load the display message setting
with open("showMessage", "r") as file:
    show_message = file.read().strip() == "1"


class PasswordGenerator(QMainWindow):
    def __init__(self):
        super().__init__()

        self.width = 500
        self.height = 500
        self.title = "Password Generator"

        self.initUI()

    def initUI(self):
        self.setGeometry(100, 100, self.width, self.height)
        self.setWindowTitle(self.title)
        self.setFixedSize(self.width, self.height)
        self.setWindowIcon(QtGui.QIcon("lock.png"))

        # Character input
        self.char_label = QLabel("Characters (comma-separated):", self)
        self.char_label.move(190, 50)
        self.char_input = QLineEdit(self)
        self.char_input.setText("a,b,c,d")
        self.char_input.setGeometry(190, 100, 100, 30)

        # Length input
        self.length_label = QLabel("Length:", self)
        self.length_label.move(190, 150)
        self.length_input = QLineEdit(self)
        self.length_input.setText("5")
        self.length_input.move(190, 200)

        # Generate button
        self.generate_button = QPushButton("Generate Password", self)
        self.generate_button.setGeometry(170, 240, 150, 30)
        self.generate_button.clicked.connect(self.generate_password)

        # Delete button
        self.delete_button = QPushButton("Delete", self)
        self.delete_button.setGeometry(10, 460, 120, 30)
        self.delete_button.clicked.connect(self.show_delete_confirmation)

        self.show()

    def generate_password(self):
        chars = self.char_input.text().split(",")
        length = int(self.length_input.text())

        password = rp.randomPass(chars, length)
        logging.info(f"Generated password: {password}")

        if show_message:
            self.show_message_box()

    def show_message_box(self):
        message = QMessageBox()
        message.setText("The password was written to passwords.txt. Show this message again?")
        message.setWindowTitle("Password Generated")
        message.setIcon(QMessageBox.Question)
        message.setStandardButtons(QMessageBox.No | QMessageBox.Yes)
        message.buttonClicked.connect(self.handle_message_box_response)
        message.exec_()

    def handle_message_box_response(self, button):
        if button.text() == "&Yes":
            pass  # No action needed if user wants to see the message again
        elif button.text() == "&No":
            with open("showMessage", "w") as file:
                file.write("0")

    def show_delete_confirmation(self):
        confirmation = QMessageBox()
        confirmation.setText("Are you sure you want to delete all saved passwords?")
        confirmation.setIcon(QMessageBox.Warning)
        confirmation.setStandardButtons(QMessageBox.Yes | QMessageBox.Cancel)
        confirmation.setDefaultButton(QMessageBox.Cancel)
        confirmation.buttonClicked.connect(self.handle_delete_confirmation)
        confirmation.exec_()

    def handle_delete_confirmation(self, button):
        if button.text() == "&Yes":
            try:
                with open("passwords.txt", "w") as file:
                    file.write("")
            except FileNotFoundError:
                QMessageBox.critical(self, "Error", "Password file not found. Please generate a password first.")
        # No action needed for Cancel

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PasswordGenerator()
    sys.exit(app.exec_())
