import os
import tempfile

from fpdf import FPDF
from PIL import Image
from pypdf import PdfWriter

DPI = 96
MM_PER_INCH = 25.4

# Page sizes in millimetres (width, height)
PAGE_SIZES = {
    "LANDSCAPE": (297, 210),  # A4 landscape
    "PORTRAIT": (210, 235),
}


def _frames_for(image_paths, drop_area):
    """Return the image cards matching image_paths, in the order currently shown in the UI."""
    frames = [w for w in drop_area.image_widgets if w.property("file_path")]
    if len(frames) != len(image_paths):
        raise ValueError("The number of image cards must match the number of image paths.")
    return frames


def _load_image(image_path, frame):
    """Open an image and apply the rotation the user chose in the preview."""
    image = Image.open(image_path).convert("RGB")
    angle = getattr(frame, "current_angle", 0)
    if angle:
        image = image.rotate(-angle, expand=True)
    return image


def _fit_on_page(image, page_width_mm, page_height_mm):
    """Scale the image to fit the page (keeping its aspect ratio) and center it on a white canvas."""
    page_w_px = int(page_width_mm * DPI / MM_PER_INCH)
    page_h_px = int(page_height_mm * DPI / MM_PER_INCH)

    scale = min(page_w_px / image.width, page_h_px / image.height)
    new_size = (max(1, int(image.width * scale)), max(1, int(image.height * scale)))
    resized = image.resize(new_size, Image.LANCZOS)

    canvas = Image.new("RGB", (page_w_px, page_h_px), (255, 255, 255))
    canvas.paste(resized, ((page_w_px - new_size[0]) // 2, (page_h_px - new_size[1]) // 2))
    return canvas


def _render_page(image, layout):
    """Build a one-page FPDF document for the image using the requested layout."""
    layout = (layout or "ORIGINAL").upper()

    if layout in PAGE_SIZES:
        page_w, page_h = PAGE_SIZES[layout]
        image = _fit_on_page(image, page_w, page_h)
    else:  # ORIGINAL: page is exactly the size of the image
        page_w = image.width * MM_PER_INCH / DPI
        page_h = image.height * MM_PER_INCH / DPI

    pdf = FPDF(unit="mm", format=(page_w, page_h))
    pdf.add_page()
    # fpdf2 accepts PIL images directly, so no temporary image files are needed
    pdf.image(image, x=0, y=0, w=page_w, h=page_h)
    return pdf


def _unique_path(directory, base_name):
    path = os.path.join(directory, base_name + ".pdf")
    i = 1
    while os.path.exists(path):
        path = os.path.join(directory, f"{base_name}_{i}.pdf")
        i += 1
    return path


def convert_images_to_pdf(image_paths, drop_area):
    """Convert each image to its own PDF, saved next to the source image. Returns the last PDF path."""
    if not image_paths:
        return None

    output_path = None
    for image_path, frame in zip(image_paths, _frames_for(image_paths, drop_area)):
        image = _load_image(image_path, frame)
        base_name = os.path.splitext(os.path.basename(image_path))[0]
        output_path = os.path.join(os.path.dirname(image_path), base_name + ".pdf")
        _render_page(image, frame.PageOrientation).output(output_path)

    return output_path


def convert_images_to_single_pdf(image_paths, drop_area):
    """Merge all images, in their on-screen order, into one PDF next to the first image."""
    if not image_paths:
        return None

    output_dir = os.path.dirname(image_paths[0])
    output_path = _unique_path(output_dir, "merged_output")

    writer = PdfWriter()
    with tempfile.TemporaryDirectory() as tmp:
        for idx, (image_path, frame) in enumerate(zip(image_paths, _frames_for(image_paths, drop_area))):
            image = _load_image(image_path, frame)
            page_path = os.path.join(tmp, f"page_{idx}.pdf")
            _render_page(image, frame.PageOrientation).output(page_path)
            writer.append(page_path)

        with open(output_path, "wb") as f_out:
            writer.write(f_out)

    return output_path
