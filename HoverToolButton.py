from PyQt6.QtWidgets import QToolButton
from PyQt6.QtCore import QVariantAnimation, QEasingCurve, QEvent
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

class HoverToolButton(QToolButton):
    def __init__(
        self,
        text,
        colorInitial=None,
        colorHover=None,
        borderRadius=0,
        width=0,
        height=0,
        maxWidth=16777215,
        maxHeight=16777215,
        colorText="black",
        textSize=16,
        textBold=False
    ):
        super().__init__()

        self.colorInitial = QColor(colorInitial)
        self.colorHover = QColor(colorHover)
        self.borderRadius = borderRadius
        self.colorText = colorText
        self.textSize = textSize
        self.textBold = textBold
        self.Toggle = False

        self.setText(text)
        self.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumSize(width, height)
        self.setMaximumSize(maxWidth, maxHeight)

        # Set initial style
        self.setStyleSheet(self._build_stylesheet(self.colorInitial))

        # Animation setup
        self.animation = QVariantAnimation(self)
        self.animation.setDuration(300)
        self.animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.animation.valueChanged.connect(self._on_animate_color)

    def _on_animate_color(self, value: QColor):
        self.setStyleSheet(self._build_stylesheet(value))

    def enterEvent(self, event: QEvent):
        if not self.Toggle:
            self._start_animation(self.colorInitial, self.colorHover)
        super().enterEvent(event)

    def leaveEvent(self, event: QEvent):
        if not self.Toggle:
            self._start_animation(self.colorHover, self.colorInitial)
        super().leaveEvent(event)

    def _start_animation(self, start_color: QColor, end_color: QColor):
        self.animation.stop()
        self.animation.setStartValue(start_color)
        self.animation.setEndValue(end_color)
        self.animation.start()

    def _build_stylesheet(self, bgColor: QColor) -> str:
        return f"""
            QToolButton {{
                background-color: {bgColor.name()};
                color: {self.colorText};
                font-size: {self.textSize}px;
                font-weight: {'bold' if self.textBold else 'normal'};
                border: none;
                border-radius: {self.borderRadius}px;
                text-align: center;
            }}
        """