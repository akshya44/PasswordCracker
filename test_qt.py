import sys
import traceback

try:
    from PyQt6.QtWidgets import QApplication, QLabel
    print("PyQt6 imported successfully")
except Exception as e:
    print("Failed to import PyQt6")
    traceback.print_exc()
    sys.exit(1)

def main():
    print("Starting QApplication...")
    app = QApplication(sys.argv)
    label = QLabel("Hello World")
    label.show()
    print("Label shown, entering exec loop...")
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
