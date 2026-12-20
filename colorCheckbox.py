from PyQt6.QtWidgets import  QCheckBox

class colorCheckbox(QCheckBox):
    def __init__(self):
        super().__init__()
        self.setFixedSize(30, 30)  # small square size
        self.setStyleSheet("""
            QCheckBox::indicator {
                width: 30px;
                height: 30px;
                border-radius: 5px;  
                border: 3px solid black;  
                background-color: #dcdede; 
            }
            QCheckBox::indicator:checked {
                background-color: #4CAF50;  
                border: 3px solid black; 
            }
        """)