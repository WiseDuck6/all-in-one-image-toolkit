
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QScrollArea
from PyQt6.QtGui import QWheelEvent


class CustomScrollArea(QScrollArea):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMouseTracking(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn) 
        self._drag_active = False
        self._drag_start_x = 0
        self._scroll_start_x = 0


    def mousePressEvent(self, event):

        if self.horizontalScrollBar().maximum() > 0:
            if event.button() == Qt.MouseButton.LeftButton:
                self._drag_active = True
                self._drag_start_x = event.globalPosition().x()
                self._scroll_start_x = self.horizontalScrollBar().value()
                event.accept()
        else:
            super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self._drag_active:
            delta_x = event.globalPosition().x() - self._drag_start_x
            self.horizontalScrollBar().setValue(self._scroll_start_x - int(delta_x))
            event.accept()
        else:
            super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if self._drag_active and event.button() == Qt.MouseButton.LeftButton:
            self._drag_active = False
            event.accept()
        else:
            super().mouseReleaseEvent(event)
    
    def wheelEvent(self, event: QWheelEvent):
        scroll_amount = event.angleDelta().y() 
        self.horizontalScrollBar().setValue(self.horizontalScrollBar().value() - scroll_amount)
        event.accept()