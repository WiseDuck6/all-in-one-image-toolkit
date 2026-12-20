
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QFrame
from PyQt6.QtWidgets import QGraphicsDropShadowEffect, QPushButton


class ClickableFrame(QFrame):
    clicked = pyqtSignal()
    all_instances = []
    selected = None
    allSelected = False

    


    def __init__(self, parent=None, image_label=None,main_window=None):
        super().__init__(parent)
        self.setObjectName("Image_Container")
        self.image_received = image_label

        ClickableFrame.all_instances.append(self)

        self.shadow = QGraphicsDropShadowEffect()
        self.shadow.setBlurRadius(15)
        self.shadow.setColor(Qt.GlobalColor.transparent)
        self.shadow.setOffset(0, 0)
        self.setGraphicsEffect(self.shadow)
        self.main_window = main_window

        self.setStyleSheet("""
            background-color: #FFFFFF;
            border-radius: 10px;
        """)

        self.close_btn = None
        self.left_btn = None
        self.right_btn = None
        self.overlay_widget = None
        self.image_label = None

        self.PageOrientation = "ORIGINAL"

    def setOverlayWidget(self, overlay_widget):
        self.overlay_widget = overlay_widget

    def setImageLabel(self, image_label):
        self.image_label = image_label
    


    def add_button(self, name, text, pos, hover_color="#555"):
        btn = QPushButton(text, self.overlay_widget)
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: rgba(0, 0, 0, 100);
                color: white;
                border: none;
                border-radius: 5px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {hover_color};
            }}
        """)
        btn.setFixedSize(30, 30)
        btn.move(*pos)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.hide()
        setattr(self, name, btn)
        return btn
    
    def remove_button(self, name):
        btn = getattr(self, name, None)
        if btn:
            btn.deleteLater()
            setattr(self, name, None)


    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and not ClickableFrame.allSelected:
            if ClickableFrame.selected != self:
                self.select_container()
            else:
                ClickableFrame.selected = None
                self.reset_style()
                self.clicked.emit()
                self.main_window.resetPortraitLandscape()
        super().mousePressEvent(event)

    def select_container(self):
        if ClickableFrame.selected != self and not ClickableFrame.allSelected:
            self.clicked.emit()

            for instance in ClickableFrame.all_instances:
                if instance != self:
                    instance.reset_style()

            self.setStyleSheet("""
                QFrame
                {
                    background-color: #b0b0b0;
                    border-radius: 10px;
                }
                QFrame#Image_Container {
                background-color: #b0b0b0;
                border-radius: 10px;
                }
            """)
            self.shadow.setColor(Qt.GlobalColor.black)
            ClickableFrame.selected = self

            if self.PageOrientation == "LANDSCAPE":
                self.main_window.setLandscapeButton()
                self.main_window.buttonLandscape.Toggle = True
                self.main_window.buttonPortrait.Toggle = False
            elif self.PageOrientation == "PORTRAIT":
                self.main_window.setPortraitButton()
                self.main_window.buttonPortrait.Toggle = True
                self.main_window.buttonLandscape.Toggle = False
            else:
                self.main_window.resetPortraitLandscape()

    def reset_style(self):
        self.setStyleSheet("""
            background-color: #dcdede;
            border-radius: 10px;
        """)
        self.shadow.setColor(Qt.GlobalColor.transparent)

    @staticmethod
    def setAllButtonsToSelected(self):
        for instance in ClickableFrame.all_instances:
            instance.setStyleSheet("""
                QFrame
                {
                    background-color: #b0b0b0;
                    border-radius: 10px;
                }
                QFrame#Image_Container {
                background-color: #b0b0b0;
                border-radius: 10px;
                }
            """)
        ClickableFrame.allSelected = True

    

