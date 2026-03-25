import sys
import signal
import random
from PySide6 import QtCore, QtWidgets, QtGui

class MyWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.hello = ["Hallo Welt", "Hei maailma", "Hola Mundo", "Привет мир"]

        self.button = QtWidgets.QPushButton("Click me!")
        self.text = QtWidgets.QLabel("Hello World",
                                     alignment=QtCore.Qt.AlignCenter)

        self.layout = QtWidgets.QVBoxLayout(self)
        self.layout.addWidget(self.text)
        self.layout.addWidget(self.button)

        self.button.clicked.connect(self.magic)

    @QtCore.Slot()
    def magic(self):
        self.text.setText(random.choice(self.hello))

def interrunptHandler(signum, frame, app=None):
    print("shutting down by user interception!")
    # Qt's event loop may not allow KeyboardInterrupt to propagate cleanly,
    # so explicitly quit the Qt application instead.
    if app is not None:
        app.quit()
    else:
        raise KeyboardInterrupt

if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    widget = MyWidget()
    widget.showFullScreen()

    # Ctrl+C sends SIGINT. Make sure the handler quits the Qt event loop.
    signal.signal(signal.SIGINT, lambda s, f: interrunptHandler(s, f, app))
    signal.signal(signal.SIGTERM, lambda s, f: interrunptHandler(s, f, app))

    # exec() returns when the Qt event loop stops (e.g. app.quit()).
    sys.exit(app.exec())
