from PyQt6.QtWidgets import *
from PyQt6.QtCore import *

import sys
inp1 = ''
inp2 = ''
def b_click():
    inp1 = inpf.toPlainText()
    text.setText(inp1)
    #print(inp1, inp2)
    inpf.clear()
def exit_click():
    Window.close()


app  = QApplication(sys.argv)
Window = QWidget()
Window.resize(800, 600)

button = QPushButton('push', Window)
button.move(100, 200)
button.resize(100, 30)

buttonExit = QPushButton('╳', Window)
buttonExit.setStyleSheet('background-color: red; color:white; font-size: 20px;')
buttonExit.move(1, 1)
buttonExit.resize(40, 30)

inpf = QTextEdit(Window)
inpf.move(100, 100)
inpf.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
inpf.resize(100, 100)

text = QLabel('', Window)
text.setWordWrap(True)
text.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
text.setStyleSheet('background-color: white; color:black;')
text.move(300, 100)
text.resize(100, 100)


button.clicked.connect(b_click)
buttonExit.clicked.connect(exit_click)


    
Window.show()

sys.exit(app.exec())
