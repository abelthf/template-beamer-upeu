#!/usr/bin/env python3
"""Extract yellow bullet rectangles from PDF page 2."""

import fitz  # PyMuPDF

pdf_path = "PLANTILLA PPT - 2026.pdf"
doc = fitz.open(pdf_path)

# Page 2 (index 1)
page = doc[1]
page_rect = page.rect
print(f"Page 2 size: {page_rect.width:.2f} x {page_rect.height:.2f}")

# Get drawings (paths/shapes)
drawings = page.get_drawings()
print(f"\nFound {len(drawings)} drawings on page 2\n")

# Look for yellow/gold rectangles (likely the bullets)
yellow_rects = []
for i, drawing in enumerate(drawings):
    rect = drawing.get("rect")
    fill_color = drawing.get("fill", None)
    
    # Check if it's yellow/gold color (around #FEC000 = RGB 254,192,0 = normalized ~0.996, 0.753, 0)
    if fill_color and len(fill_color) == 3:
        r, g, b = fill_color
        # Check if it's a yellowish color
        if r > 0.9 and g > 0.6 and g < 0.9 and b < 0.1:
            print(f"Drawing {i} - Yellow/Gold rectangle:")
            print(f"  Rect: x0={rect.x0:.2f}, y0={rect.y0:.2f}, x1={rect.x1:.2f}, y1={rect.y1:.2f}")
            print(f"  Width: {rect.width:.2f}, Height: {rect.height:.2f}")
            print(f"  Fill RGB: {fill_color}")
            print()

doc.close()
