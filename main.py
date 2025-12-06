import re
import fitz
import sys
from pathlib import Path
import tempfile
import shutil

IMAGE_TAG_PATTERN = re.compile(r"<\$imagepage:(.*?)>")


def replace_imagepage(pdf_path, image_root):
    pdf_path = Path(pdf_path)
    image_root = Path(image_root)

    if not pdf_path.exists():
        print(f"PDF not found: {pdf_path}")
        return

    if not image_root.exists():
        print(f"Image directory not found: {image_root}")
        return

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp_pdf_path = Path(tmp.name)

    doc = fitz.open(pdf_path)
    pages_to_replace = []

    for i, page in enumerate(doc):
        text = page.get_text("text")
        match = IMAGE_TAG_PATTERN.search(text)
        if match:
            rel_img_path = match.group(1).strip()
            img_path = image_root / rel_img_path
            pages_to_replace.append((i, rel_img_path, img_path))

    if not pages_to_replace:
        print("No <$imagepage:...> tags found.")
        doc.save(tmp_pdf_path)
        doc.close()
        shutil.move(tmp_pdf_path, pdf_path)
        return

    for page_index, rel_img, img_path in pages_to_replace:
        if not img_path.exists():
            print(f"[WARN] Missing image: {rel_img} (looked in {img_path})")
            continue

        page = doc[page_index]
        page.clean_contents()
        rect = page.rect
        page.insert_image(rect, filename=str(img_path))

        print(f"Replaced page {page_index + 1} with {rel_img}")

    doc.save(tmp_pdf_path)
    doc.close()

    shutil.move(tmp_pdf_path, pdf_path)
    print(f"Done. Updated original PDF: {pdf_path}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python main.py input.pdf image_directory")
        sys.exit(1)

    replace_imagepage(sys.argv[1], sys.argv[2])