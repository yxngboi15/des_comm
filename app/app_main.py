from PyQt5 import QtWidgets, QtCore
import sys
from app.app import Ui_Dialog  # Your generated .py file with QLineEdit
from logic.main_log import Bot
class MyDialog(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.bot = Bot()

        # Remove window frame and title bar
        self.setWindowFlags(
            QtCore.Qt.FramelessWindowHint |
            QtCore.Qt.WindowStaysOnTopHint
            )

        # Make the entire dialog transparent
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground, True)

        # Make only the text visible in the QLineEdit
        self.ui.QLineEdit.setStyleSheet("""
            QLineEdit {
                background-color: 255, 255, 255;
                color: red;          /* Text color */
                border: none;          /* Remove border */
                font-size: 15px;       /* Optional font size */
            }
        """)

        # Enable transparent background for QLineEdit itself
        self.ui.QLineEdit.setAttribute(QtCore.Qt.WA_TranslucentBackground, True)

        self.ui.QLineEdit.returnPressed.connect(self.handle_input)

    def handle_input(self):
        user_text = self.ui.QLineEdit.text()
        response = self.bot.respond(user_text)
        print(response)
        self.ui.QLineEdit.clear()

        match response:
            case "desktop":
                active_title = self.bot.get_active_window_title("Dialog")
                print(f"active title: {active_title}")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    dialog = MyDialog()
    dialog.show()
    sys.exit(app.exec_())