from PyQt6.QtWidgets import QPushButton
from PyQt6.QtCore import Qt, QRectF, pyqtSignal
from PyQt6.QtGui import QPixmap, QPainter, QPainterPath, QTransform
from PyQt6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel, QWidget, QFileDialog, QSpacerItem, QSizePolicy, QStackedLayout
from customScrollArea import CustomScrollArea
from clickableFrame import ClickableFrame




class DropImageArea(QFrame):
    conversionDone = pyqtSignal(str, bool)
    buttonChanged = pyqtSignal(str)
    def __init__(self, width, height, background_color, parent=None):
        super().__init__()
        self.setAcceptDrops(True)
        self.setStyleSheet(f"background-color: {background_color};")
        self.setFixedSize(width, height)
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.parent = parent

        self.image_widgets = []
        self.clickableFrameList = []
        self.stretch_widgets = []
        self.image_original_order = []
        self.ContainerWidth = None

        self.stateOfImageOrder = "ORIGINAL"

        self._init_ui()

    def _init_ui(self):
        main_layout = QVBoxLayout(self)
        self.setLayout(main_layout)

        scroll_area = CustomScrollArea(self)
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setStyleSheet("QScrollBar { background: transparent; width: 0px; height: 0px; }")

        scroll_content = QWidget()
        self.layout = QHBoxLayout(scroll_content)
        self.layout.setContentsMargins(20, 0, 20, 0)
        scroll_content.setLayout(self.layout)

        scroll_area.setWidget(scroll_content)
        main_layout.addWidget(scroll_area)

        self.prompt_label = self._create_prompt_label()
        self.layout.addWidget(self.prompt_label)

    def _create_prompt_label(self):
        label = QLabel("Drag and drop files here\nor click to select")
        label.setStyleSheet("font-size: 16px; color: black;")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        return label

    def _create_button(self, text, pos, parent, hover_color="#555"):
        button = QPushButton(text, parent)
        button.setStyleSheet(f"""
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
        button.setFixedSize(30, 30)
        button.move(*pos)
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        button.hide()
        return button

    def add_image(self, file_path: str):
        pixmap = QPixmap(file_path)
        if pixmap.isNull():
            return

        if self.prompt_label:
            self.layout.removeWidget(self.prompt_label)
            self.prompt_label.deleteLater()
            self.prompt_label = None

        container = ClickableFrame(self, file_path, self.parent)
        self.clickableFrameList.append(container)
        if ClickableFrame.allSelected:
            container.setStyleSheet("""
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
        else:
            container.setStyleSheet("background-color: #dcdede; border-radius: 10px;")
        container.setFixedSize(300, 330)
        container.setProperty("file_path", file_path)
        self.ContainerWidth = container.width()

        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(0, 0, 0, 0)
        container_layout.setSpacing(0)

        # Image + overlay
        image_overlay_widget = QWidget()
        image_overlay_widget.setFixedSize(container.width(), 300)
        image_overlay_widget.setStyleSheet("background: transparent;")
        overlay_layout = QStackedLayout(image_overlay_widget)
        overlay_layout.setContentsMargins(0, 0, 0, 0)

        container.setOverlayWidget(image_overlay_widget)

        image_label = QLabel()
        image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        scaled = pixmap.scaled(container.width() - 10, 300, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        image_label.setPixmap(get_top_rounded_pixmap(scaled, 10))
        image_label.setStyleSheet("border: none; background-color: transparent;")

        container.original_pixmap = pixmap  
        container.current_angle = 0 

        # Wrap image_label in a widget with a layout to center it
        image_wrapper = QWidget()
        wrapper_layout = QHBoxLayout(image_wrapper)
        wrapper_layout.setContentsMargins(0, 0, 0, 0)
        wrapper_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        wrapper_layout.addWidget(image_label)

        overlay_layout.addWidget(image_wrapper)

        container.setImageLabel(image_label)

        # Close / navigation buttons
        container.close_btn = container.add_button("close_btn", "✕", (container.width() - 35, 5), hover_color="red")
        container.close_btn.clicked.connect(lambda: self.delete_image(container))

        container.left_btn = container.add_button("left_btn", "⯇", (5, 150))
        container.left_btn.clicked.connect(lambda: self.move_image_left(container))

        container.right_btn = container.add_button("right_btn", "⯈", (container.width() - 35, 150))
        container.right_btn.clicked.connect(lambda: self.move_image_right(container))

        container.rotate_btn = container.add_button("rotate_btn", "⟳", ((5, 5)))
        container.rotate_btn.clicked.connect(lambda: (container.select_container(),  
                                                    self.rotate_image(container),
                                                    self.SetImageMode(container.PageOrientation, self.parent.buttonLandscape if container.PageOrientation == "PORTRAIT" else self.parent.buttonPortrait, 
                                                                      self.parent.buttonPortrait if container.PageOrientation == "LANDSCAPE" else self.parent.buttonLandscape, 
                                                                        from_user_toggle=False
                                                    )))


        # File label
        file_label = QLabel(file_path.split("/")[-1])
        file_label.setStyleSheet("font-size: 12px; color: black;")
        file_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        file_label.setFixedHeight(20)
        file_label.setFixedWidth(300)
        file_label.setWordWrap(True)

        # Assemble
        container_layout.addWidget(image_overlay_widget)
        container_layout.addStretch()
        container_layout.addWidget(file_label, alignment=Qt.AlignmentFlag.AlignBottom)

        container.setMouseTracking(True)
        container.enterEvent = lambda e, c=container: self.show_overlay_buttons(e, [c.left_btn, c.right_btn, c.close_btn, c.rotate_btn])
        container.leaveEvent = lambda e, c=container: self.hide_overlay_buttons(e, [c.left_btn, c.right_btn, c.close_btn, c.rotate_btn])  

        self.image_widgets.append(container)
        self.addImagetoUi(self.image_widgets)

        self.layout.addStretch()
        self.stretch_widgets.append(self.layout.itemAt(self.layout.count() - 1))

        self.SetImageOriginalOrder(self.image_widgets)
        self.update_navigation_buttons() 
    
    def update_navigation_buttons(self):
        for i, container in enumerate(self.image_widgets):
            if i == 0:
                container.remove_button("left_btn")
            else:
                if not container.left_btn:
                    container.left_btn = container.add_button("left_btn", "⯇", (5, 150))
                    container.left_btn.clicked.connect(lambda _, c=container: self.move_image_left(c))

            if i == len(self.image_widgets) - 1:
                container.remove_button("right_btn")
            else:
                if not container.right_btn:
                    container.right_btn = container.add_button("right_btn", "⯈", (container.width() - 35, 150))
                    container.right_btn.clicked.connect(lambda _, c=container: self.move_image_right(c))
        

    def show_overlay_buttons(self, event, buttons):
        for btn in buttons:
            if btn is not None:
                btn.show()

    def hide_overlay_buttons(self, event, buttons):
        for btn in buttons:
            if btn is not None:
                btn.hide()

    def delete_image(self, container):
        if container in self.image_widgets:
            self.image_widgets.remove(container)
        if container in ClickableFrame.all_instances:
            ClickableFrame.all_instances.remove(container)
            if ClickableFrame.selected == container:
                ClickableFrame.selected = None
                self.parent.resetPortraitLandscape()
                
        self.addImagetoUi(self.image_widgets)

        if self.image_widgets:
            self.layout.addStretch()
        else:
            if self.stretch_widgets:
                self.layout.removeItem(self.stretch_widgets.pop())
            self.prompt_label = self._create_prompt_label()
            self.layout.addWidget(self.prompt_label)

        container.deleteLater()
        self.update_navigation_buttons() 

    def addImagetoUi(self, array: list):
        while self.layout.count():
            item = self.layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.setParent(None)
            else:
                del item
        for container in array:
            self.layout.addWidget(container)
            self.layout.addItem(QSpacerItem(20, 0, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum))
        if self.image_widgets:
            self.layout.addStretch()

    def dragEnterEvent(self, event):
        event.acceptProposedAction() if event.mimeData().hasUrls() else event.ignore()

    def dropEvent(self, event):
        if event.mimeData().hasUrls():
            for url in event.mimeData().urls():
                self.add_image(url.toLocalFile())

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            clicked_widget = self.childAt(event.pos())

            if not any(widget is clicked_widget or widget.isAncestorOf(clicked_widget) for widget in self.image_widgets):
                self.dialog = QFileDialog(None, "Open File")
                self.dialog.setFileMode(QFileDialog.FileMode.ExistingFiles)
                self.dialog.setNameFilter("Images (*.png *.jpg *.jpeg *.bmp *.gif)")
                self.dialog.setOption(QFileDialog.Option.DontUseNativeDialog, False)
                self.dialog.filesSelected.connect(self.handle_selected_files)
                self.dialog.show()
            


        super().mousePressEvent(event)

    def handle_selected_files(self, file_paths):
        if self.prompt_label:
            self.layout.removeWidget(self.prompt_label)
            self.prompt_label.deleteLater()
            self.prompt_label = None
        for file_path in file_paths:
            self.add_image(file_path)

    def clear_images(self):
        while self.layout.count():
            item = self.layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.setParent(None)
            else:
                del item
            
        self.image_widgets.clear()
        self.stretch_widgets.clear()

        ClickableFrame.all_instances.clear()
        ClickableFrame.selected = None

        self.parent.resetPortraitLandscape()

        self.prompt_label = self._create_prompt_label()
        self.layout.addWidget(self.prompt_label)
    
        success = True
        message = "Images have been converted to PDF successfully."
        self.conversionDone.emit(message, success)
    

    def move_image_left(self, container):
        idx = self.image_widgets.index(container)
        if idx > 0:
            self.image_widgets[idx], self.image_widgets[idx - 1] = self.image_widgets[idx - 1], self.image_widgets[idx]
            self.addImagetoUi(self.image_widgets)
        self.update_navigation_buttons() 
        

    def move_image_right(self, container):
        idx = self.image_widgets.index(container)
        if idx < len(self.image_widgets) - 1:
            self.image_widgets[idx], self.image_widgets[idx + 1] = self.image_widgets[idx + 1], self.image_widgets[idx]
            self.addImagetoUi(self.image_widgets)
        self.update_navigation_buttons() 

    def rotate_image(self, container):
        if not hasattr(container, "original_pixmap"):
            return

        container.current_angle = (container.current_angle + 90) % 360  
        transform = QTransform().rotate(container.current_angle)

        rotated_pixmap = container.original_pixmap.transformed(transform, Qt.TransformationMode.SmoothTransformation)

        scaled = rotated_pixmap.scaled(
            container.width() - 10, 300, 
            Qt.AspectRatioMode.KeepAspectRatio, 
            Qt.TransformationMode.SmoothTransformation
        )

        container.image_label.setPixmap(get_top_rounded_pixmap(scaled, 10))

        

    def sort_images(self):
        if self.image_widgets != []:
            if self.stateOfImageOrder == "ORIGINAL":
                self.image_widgets.sort(key=lambda x: x.property("file_path"))
                self.stateOfImageOrder = "SORTED"
                self.buttonChanged.emit("SORTED")
                self.addImagetoUi(self.image_widgets)
            elif self.stateOfImageOrder == "SORTED":
                self.image_widgets.sort(key=lambda x: x.property("file_path"), reverse=True)
                self.stateOfImageOrder = "REVERSED"
                self.addImagetoUi(self.image_widgets)
                self.buttonChanged.emit("REVERSED")
            elif self.stateOfImageOrder == "REVERSED":
                self.image_widgets = self.image_original_order.copy()
                self.stateOfImageOrder = "ORIGINAL"
                self.addImagetoUi(self.image_widgets)
                self.buttonChanged.emit("ORIGINAL")

    def SetImageOriginalOrder(self, order):
        self.image_original_order = order.copy()
        self.stateOfImageOrder = "ORIGINAL"

    def SetImageMode(self, mode: str, Button, otherButton, *, from_user_toggle=True):
        if mode == "PORTRAIT":
            width, height = 240, 300
            frame_bg_color = "white"
            page_orientation = "PORTRAIT"
        elif mode == "LANDSCAPE":
            width, height = 300, 240
            frame_bg_color = "white"
            page_orientation = "LANDSCAPE"
        elif mode == "ORIGINAL":
            width, height = self.ContainerWidth - 10, 300
            frame_bg_color = "transparent"
            page_orientation = "ORIGINAL"
        else:
            return  

        def apply_to_frame(frame):
            if hasattr(frame, "image_label") and frame.image_label:
                current_pixmap = frame.image_label.pixmap()
                if current_pixmap:
                    resized_pixmap = current_pixmap.scaled(
                        width, height,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                    frame.image_label.setPixmap(resized_pixmap)

                frame.image_label.setFixedSize(width, height)
                frame.image_label.setStyleSheet(f"border: none; background-color: {frame_bg_color};")
                frame.PageOrientation = page_orientation

        if ClickableFrame.selected and not ClickableFrame.allSelected:
            frame = ClickableFrame.selected

            if frame.PageOrientation == page_orientation and from_user_toggle:
                if mode != "ORIGINAL":
                    self.SetImageMode("ORIGINAL", Button, otherButton)
                Button.setStyleSheet("background-color: #dcdede; color: black; border: none; font-weight: bold; border-radius: 10px; font-size: 16px;")
                Button.Toggle = False
                return
            else:
                apply_to_frame(frame)

        elif ClickableFrame.allSelected:
            for frame in ClickableFrame.all_instances:
                apply_to_frame(frame)
        if mode != "ORIGINAL":
            Button.setStyleSheet("background-color: #b0b0b0; color: black; border-radius: 5px; font-weight: bold; font-size: 16px;")
            Button.Toggle = True
            otherButton.setStyleSheet("background-color: #dcdede; color: black; border: none; font-weight: bold; border-radius: 10px; font-size: 16px;")
            otherButton.Toggle = False
            
    def setCheckBoxState(self, state):
        if state:
            ClickableFrame.selected = ClickableFrame.all_instances
            ClickableFrame.setAllButtonsToSelected(self)
            self.parent.resetPortraitLandscape()
        else:
            ClickableFrame.allSelected = False
            ClickableFrame.selected = None
            for instance in ClickableFrame.all_instances:
                instance.reset_style()
                self.parent.resetPortraitLandscape()
            




        
def get_top_rounded_pixmap(pixmap: QPixmap, radius: int) -> QPixmap:

    size = pixmap.size()
    rounded_pixmap = QPixmap(size)
    rounded_pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(rounded_pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)

    path = QPainterPath()

    path.addRoundedRect(QRectF(0, 0, size.width(), size.height()), radius, radius)

    painter.setClipPath(path)

    painter.drawPixmap(0, 0, pixmap)
    painter.end()

    return rounded_pixmap