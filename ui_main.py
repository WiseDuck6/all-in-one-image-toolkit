from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QHBoxLayout, QStackedWidget, QSpacerItem, QSizePolicy, QComboBox
)
from PyQt6.QtGui import QGuiApplication,QIcon
from PyQt6.QtCore import Qt, QSize
import os

from pdfConverter import convert_images_to_single_pdf
from pdfConverter import convert_images_to_pdf
from hoverButton import HoverButton
from dropImageArea import DropImageArea
from HoverToolButton import HoverToolButton
from colorCheckbox import colorCheckbox

ICON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons")


def icon(name):
    return QIcon(os.path.join(ICON_DIR, name))


class MainWindow(QWidget):

   
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Image to PDF Converter")
        self.merge_enabled = False
        self.buttonPortrait = None
        self.buttonLandscape = None
        

        screen = QGuiApplication.primaryScreen()
        size = screen.availableGeometry()
        self.resize(size.width(), size.height())
        self.move(0, 0)

        self.successFailure = QLabel("")
        self.successFailure.setFixedHeight(25)

        self.init_ui()

    def init_ui(self):
        # Set the main layout for the window
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        mainNavBar = QWidget()
        mainNavBar.setFixedHeight(50)

        # all elements in the nav bar 
        nav_layout = QHBoxLayout()
        nav_layout.setContentsMargins(0, 0, 0, 0)
        nav_layout.setSpacing(0)
        nav_convert = HoverButton("Image to PDF", colorInitial="#F3F3F3", colorHover="#c7c7c7", borderRadius=0, width=200, height=50, textSize=24, textBold=True)
        
        nav_compression = HoverButton("Image Compression", colorInitial="#F3F3F3", colorHover="#c7c7c7", borderRadius=0, width=200, height=50, textSize=24, textBold=True)
       
        nav_layout.addWidget(nav_convert)
        nav_layout.addWidget(nav_compression)
        mainNavBar.setLayout(nav_layout)
        layout.addWidget(mainNavBar)  

        # Create a stacked widget to hold the different pages
        self.pages = QStackedWidget()

        # Convert page
        convert_page = QWidget()
        layout_convert = QVBoxLayout()
        layout_convert.setContentsMargins(0, 0, 0, 0)
        layout_convert.setSpacing(0)
        convert_title = QLabel("Image to PDF Converter")
        convert_title.setStyleSheet("font-size: 24px; font-weight: bold; color: black;")
        convert_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        convert_title.setFixedHeight(150)
        layout_convert.addWidget(convert_title)

        section_convert = DropImageArea(1200,360, background_color="#D9EAFD",parent=self)
        layout_convert.addWidget(section_convert, alignment=Qt.AlignmentFlag.AlignHCenter)

        CheckBox = colorCheckbox()
        CheckBox.clicked.connect(lambda: section_convert.setCheckBoxState(CheckBox.isChecked()))
        CheckBox.setStyleSheet("QCheckBox::indicator { width: 40px; height: 40px; }")
        CheckBox.setCursor(Qt.CursorShape.PointingHandCursor)

        labelSelectAll = QLabel("Select All Images")
        labelSelectAll.setStyleSheet("font-size: 18px; font-weight: bold; color: black;")
        
        hbox = QHBoxLayout()
        hbox.addSpacerItem(QSpacerItem(350, 0, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)) 
        hbox.addWidget(CheckBox, alignment=Qt.AlignmentFlag.AlignVCenter)
        hbox.addSpacerItem(QSpacerItem(10, 0, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum))
        hbox.addWidget(labelSelectAll, alignment=Qt.AlignmentFlag.AlignVCenter)
        hbox.addStretch()
        layout_convert.addLayout(hbox)




        image_settings_container = QWidget()
        image_settings_container.setFixedSize(600, 200)
        image_settings = QHBoxLayout()
        image_settings.setContentsMargins(0, 0, 0, 0)
        image_settings_container.setLayout(image_settings)

        Page_Orientation = QVBoxLayout()
        Page_Orientation.setContentsMargins(0, 0, 0, 0)
        Page_Orientation.setSpacing(10)
        subtitle = QLabel("Page Orientation")
        subtitle.setFixedHeight(20)
        subtitle.setStyleSheet("font-size: 18px; font-weight: bold; color: black;")
        Button_Orientation = QHBoxLayout()
        Button_Orientation.setContentsMargins(0, 0, 0, 0)

        portraitButton = HoverToolButton("Portrait", colorInitial="#dcdede", colorHover="#c7c7c7", borderRadius=10, width=120, height=140, maxWidth=120, maxHeight=140, colorText="black", textSize=16, textBold=True)
        portraitButton.setIcon(icon("portrait_icon.png"))
        portraitButton.setIconSize(QSize(75, 75))
        portraitButton.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        portraitButton.setCursor(Qt.CursorShape.PointingHandCursor)
        portraitButton.setContentsMargins(0, 0, 0, 0)
        self.buttonPortrait = portraitButton


        landscapeButton = HoverToolButton("Landscape", colorInitial="#dcdede", colorHover="#c7c7c7", borderRadius=10, width=120, height=140, maxWidth=120, maxHeight=140, colorText="black", textSize=16, textBold=True)
        landscapeButton.setIcon(icon("landscape_icon.png"))
        landscapeButton.setIconSize(QSize(75, 75))
        landscapeButton.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        landscapeButton.setCursor(Qt.CursorShape.PointingHandCursor)
        landscapeButton.setContentsMargins(0, 0, 0, 0)
        self.buttonLandscape = landscapeButton


        portraitButton.clicked.connect(lambda: section_convert.SetImageMode("PORTRAIT", portraitButton, landscapeButton))
        landscapeButton.clicked.connect(lambda: section_convert.SetImageMode("LANDSCAPE", landscapeButton, portraitButton))


        Merge_all = QVBoxLayout()
        Merge_all.setContentsMargins(0, 0, 0, 0)
        Merge_all.setSpacing(10)

        subtitle2 = QLabel("Merge All Images To One PDF")
        subtitle2.setFixedHeight(20)
        subtitle2.setStyleSheet("font-size: 18px; font-weight: bold; color: black;")

        
        self.mergeButton = HoverButton("Merge: OFF", colorInitial="#dcdede", colorHover="#c7c7c7", borderRadius=10, width=100, height=50,maxWidth=100, maxHeight=50, colorText="black", textSize=16, textBold=True)
        self.mergeButton.setCursor(Qt.CursorShape.PointingHandCursor)
        self.mergeButton.clicked.connect(self.enable_merge_mode)
    

        Button_Orientation.addWidget(portraitButton, alignment=Qt.AlignmentFlag.AlignCenter)
        Button_Orientation.addWidget(landscapeButton, alignment=Qt.AlignmentFlag.AlignCenter)
        Page_Orientation.addWidget(subtitle, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)
        Page_Orientation.addLayout(Button_Orientation)
        Page_Orientation.setAlignment(Qt.AlignmentFlag.AlignLeft)
        image_settings.addLayout(Page_Orientation)



        Merge_all.addWidget(subtitle2, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)
        Merge_all.addWidget(self.mergeButton, alignment=Qt.AlignmentFlag.AlignCenter)
        Merge_all.setAlignment(Qt.AlignmentFlag.AlignRight)
        image_settings.addLayout(Merge_all)

        layout_convert.addWidget(image_settings_container, alignment=Qt.AlignmentFlag.AlignHCenter)


        spacer = QSpacerItem(10, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)  
        layout_convert.addItem(spacer)

        section_convert.conversionDone.connect(self.success_failure_message)
        layout_convert.addWidget(self.successFailure, alignment=Qt.AlignmentFlag.AlignHCenter)

        spacer = QSpacerItem(10, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        layout_convert.addItem(spacer)

        btn_convert = HoverButton("Convert to PDF", colorInitial="#4CAF50", colorHover="#45A049", borderRadius=5, width=200, height=50, colorText="white", textSize=20, textBold=True)
        btn_convert.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_convert.clicked.connect(lambda: self.convert(section_convert))
        layout_convert.addWidget(btn_convert, alignment=Qt.AlignmentFlag.AlignHCenter)


        spacer = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        layout_convert.addItem(spacer)


        sortButton = HoverButton("Sort Images", colorInitial="#D9EAFD", colorHover="#BFDDF9", borderRadius=5, width=120, height=35,maxWidth=120, maxHeight=35)
        sortButton.setIcon(icon("original.png"))  
        section_convert.buttonChanged.connect(lambda state: self.changeIcon(state, sortButton))


        sortButton.setCursor(Qt.CursorShape.PointingHandCursor)
        sortButton.clicked.connect(lambda: section_convert.sort_images())
        layout_convert.addWidget(sortButton, alignment=Qt.AlignmentFlag.AlignHCenter, stretch=1)

        layout_convert.addStretch()
        convert_page.setLayout(layout_convert)  


        # Compression page
        compress_page = QWidget()
        layout_compress = QVBoxLayout()
        layout_compress.setContentsMargins(0, 0, 0, 0)
        layout_compress.setSpacing(0)
        compress_title = QLabel("Image Compression")
        compress_title.setStyleSheet("font-size: 24px; font-weight: bold; color: black;")
        compress_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        compress_title.setFixedHeight(150)
        layout_compress.addWidget(compress_title)

        section_compress = DropImageArea(600,700, background_color="#D9EAFD")
        layout_compress.addWidget(section_compress, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout_compress.addStretch()
        
        compress_page.setLayout(layout_compress)  

        # Add pages to the stacked widget
        self.pages.addWidget(convert_page)
        self.pages.addWidget(compress_page)
        layout.addWidget(self.pages)

        # Switch between pages when nav buttons are clicked
        nav_convert.clicked.connect(lambda: self.pages.setCurrentIndex(0))
        nav_compression.clicked.connect(lambda: self.pages.setCurrentIndex(1))


        self.setLayout(layout)


    
    def convert(self, drop_area):
        if not drop_area.image_widgets:
            return
        image_paths = [w.property("file_path") for w in drop_area.image_widgets if w.property("file_path")]
        converter = convert_images_to_single_pdf if self.merge_enabled else convert_images_to_pdf
        try:
            converter(image_paths, drop_area)
        except Exception as error:
            self.success_failure_message(f"Conversion failed: {error}", success=False)
            return
        drop_area.clear_images()

    def success_failure_message(self, message, success=True):
        self.successFailure.setText(message)
        if success:
            self.successFailure.setStyleSheet("color: green; font-size: 16px;")
        else:
            self.successFailure.setStyleSheet("color: red; font-size: 16px;")
        self.successFailure.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.successFailure.setFixedHeight(25)
        self.successFailure.setFixedWidth(800)
        self.successFailure.setWordWrap(True)
    
    def clear_success_failure_message(self):
        self.successFailure.clear()
        self.successFailure.setStyleSheet("")
        self.successFailure.setFixedHeight(25)
        self.successFailure.setFixedWidth(0)
    
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clear_success_failure_message()
        super().mousePressEvent(event)
    
    def changeIcon(self, typeOfIcon, sortButton):
        if typeOfIcon == "SORTED":
            sortButton.setIcon(icon("order.png"))
        elif typeOfIcon == "REVERSED":
            sortButton.setIcon(icon("reverse.png"))
        elif typeOfIcon == "ORIGINAL":
            sortButton.setIcon(icon("original.png"))
        
    
    def enable_merge_mode(self):
        self.merge_enabled = not self.merge_enabled  

        if self.merge_enabled:
            self.mergeButton.setText("Merge: ON")
            self.mergeButton.setStyleSheet("""
                QPushButton {
                    background-color: #4CAF50;
                    border-radius: 10px;
                    color: white;
                    font-weight: bold;
                    font-size: 16px;
                }
                QPushButton:hover {
                    background-color: #45A049;
                }
            """)
        else:
            self.mergeButton.setText("Merge: OFF")
            self.mergeButton.setStyleSheet("""
                QPushButton {
                    background-color: #dcdede;
                    border-radius: 10px;
                    color: black;
                    font-weight: bold;
                    font-size: 16px;
                }
                QPushButton:hover {
                    background-color: #c7c7c7;
                }
            """)
    def resetPortraitLandscape(self):

        self.buttonPortrait.setStyleSheet("background-color: #dcdede; color: black; border: none;  font-weight: bold; border-radius: 10px; font-size: 16px;")
        self.buttonLandscape.setStyleSheet("background-color: #dcdede; color: black; border: none;  font-weight: bold; border-radius: 10px; font-size: 16px;")

    def setPortraitButton(self):

        self.buttonPortrait.setStyleSheet("background-color: #b0b0b0; color: black; border: none;  font-weight: bold; border-radius: 10px; font-size: 16px;")
        self.buttonLandscape.setStyleSheet("background-color: #dcdede; color: black; border: none;  font-weight: bold; border-radius: 10px; font-size: 16px;")

    def setLandscapeButton(self):

        self.buttonLandscape.setStyleSheet("background-color: #b0b0b0; color: black; border: none;  font-weight: bold; border-radius: 10px; font-size: 16px;")
        self.buttonPortrait.setStyleSheet("background-color: #dcdede; color: black; border: none;  font-weight: bold; border-radius: 10px; font-size: 16px;")

