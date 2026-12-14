from PyQt6.QtWidgets import *
import sqlite3
conn = sqlite3.connect("area.db")
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY AUTOINCREMENT, a REAL, b REAL, shape TEXT, result REAL)")
conn.commit()
conn.close()

def calc(shape):
    try:
        a = float(input_a.text())
        b = float(input_b.text())
    except ValueError:
            result_label.setText("Input numbers")
            return
    if a<=0 or b<=0:
            result_label.setText("Numbers are supposed to be >0")
            return
    if shape == "rectangle":
            area = a*b
    else:
            area = 0.5*a*b


    conn = sqlite3.connect("area.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO history (a, b, shape, result) VALUES (?, ?, ?, ?)", (a, b, shape, area))
    conn.commit()
    conn.close()
    result_label.setText("Area of the " + shape + " is " + str(area))

app = QApplication([])
window = QWidget()
window.setWindowTitle("Area calculator")

input_a = QLineEdit()
input_a.setPlaceholderText("Len a")
input_b = QLineEdit()
input_b.setPlaceholderText("Len b")

btn_rect = QPushButton("Rectangle area")
btn_tri = QPushButton("Triangle area")
result_label = QLabel("Result: ")

layout = QVBoxLayout()
layout.addWidget(input_a)
layout.addWidget(input_b)
layout.addWidget(btn_rect)
layout.addWidget(btn_tri)
layout.addWidget(result_label)

window.setLayout(layout)

btn_rect.clicked.connect(lambda: calc("rectangle"))
btn_tri.clicked.connect(lambda: calc("triangle"))

window.show()
app.exec()
