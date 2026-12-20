from PyQt6.QtWidgets import QPushButton
from PyQt6.QtCore import Qt

class HoverButton(QPushButton):
    def __init__(self, text, colorInitial=None, colorHover=None, borderRadius=0, width=0, height=0, maxWidth=16777215, maxHeight=16777215, colorText="black",textSize=16,textBold=False):
        super().__init__(text)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumWidth(width)
        self.setMinimumHeight(height)
        self.setMaximumWidth(maxWidth)
        self.setMaximumHeight(maxHeight)



        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {colorInitial};
                color: {colorText};
                font-size: {textSize}px;
                font-weight: {'bold' if textBold else 'normal'};
                border: none;
                border-radius: {borderRadius}px;
                text-align: center;
            }}
            QPushButton:hover {{
                background-color: {colorHover};
            }}
        """)