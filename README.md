# All-in-One Image Toolkit

A desktop app for turning images into PDFs, built with **Python and PyQt6**. Drag in photos, scans or screenshots. Then reorder and rotate them, pick a page orientation for each one, and export them as separate PDFs or merge them into a single document.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![PyQt6](https://img.shields.io/badge/PyQt6-41CD52?logo=qt&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-image_processing-blue)
![pypdf](https://img.shields.io/badge/pypdf-PDF_merging-red)

![Image Toolkit main window](docs/screenshot.png)

---

## Features

- **Drag-and-drop import:** drop image files onto the window, or click to open a file picker. PNG, JPG, BMP and GIF are supported.
- **Live preview strip:** a horizontal gallery of image cards. Scroll it with the mouse wheel or click and drag.
- **Per-image controls:** hover a card to rotate it 90°, move it left or right, or remove it.
- **Selection:** click a card to select it, or use **Select All Images** to apply settings to every image.
- **Page orientation:** Portrait, Landscape, or Original (the page matches the image size). Images are scaled to fit and centered on a white page, keeping their proportions.
- **Merge mode:** export every image as one multi-page PDF in on-screen order, or one PDF per image.
- **Sorting:** one button cycles through name-ascending, name-descending and original order.
- **Feedback:** a success or error message after each conversion.

---

## Getting started

**Requirements:** Python 3.10 or newer.

```bash
git clone https://github.com/WiseDuck6/all-in-one-image-toolkit.git
cd all-in-one-image-toolkit
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

PDFs are saved in the same folder as the source images. Merged exports are named `merged_output.pdf`, then `merged_output_1.pdf` and so on, so existing files are never overwritten.

---

## How it works

| File | Responsibility |
|------|----------------|
| `main.py` | Entry point, creates the `QApplication` and main window |
| `ui_main.py` | Main window: navigation bar, pages in a `QStackedWidget`, orientation, merge and convert controls |
| `dropImageArea.py` | Drop zone and preview strip: import, card creation, reorder, rotate, delete, sort, orientation preview |
| `clickableFrame.py` | Image card widget with selection state, drop shadow and hover overlay buttons |
| `customScrollArea.py` | Horizontal scroll area with mouse-wheel and click-and-drag scrolling |
| `hoverButton.py`, `HoverToolButton.py`, `colorCheckbox.py` | Reusable styled widgets; `HoverToolButton` animates its hover color with `QVariantAnimation` |
| `pdfConverter.py` | PDF export: applies rotation, fits images to the page with Pillow, renders pages with fpdf2, merges with pypdf |

The UI and the PDF logic are kept separate. The converter reads each card's rotation and orientation in the order shown on screen, so what you see in the preview is what ends up in the PDF.

---

## Roadmap

- [ ] **Image compression** tab (the page and drop zone are in place; the compression step is not built yet)
- [ ] Custom output folder and file name
- [ ] More page sizes (Letter, A3)
