import sys
from PyQt6.QtWidgets import QApplication
from src.gui import PasswordAssessmentApp

def main():
    app = QApplication(sys.argv)
    window = PasswordAssessmentApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
