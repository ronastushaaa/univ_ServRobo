import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Настройка основного окна
        self.setWindowTitle("Моё первое приложение на PyQt5")
        self.setGeometry(100, 100, 400, 300)  # x, y, ширина, высота
        
        # Создаём центральный виджет и layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # Добавляем метку (текст)
        self.label = QLabel("Нажми на кнопку")
        self.label.setAlignment(Qt.AlignCenter)  # Выравнивание по центру
        layout.addWidget(self.label)
        
        # Добавляем кнопку
        button = QPushButton("Нажми меня!")
        button.clicked.connect(self.on_button_click)  # Привязываем событие
        layout.addWidget(button)
        
    def on_button_click(self):
        # Меняем текст метки при нажатии на кнопку
        self.label.setText("Кнопка нажата! 🎉")

# Запуск приложения
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


