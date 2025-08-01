from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib import utils
import os
import textwrap

def generate_report(username, task_description, image_path, output_path):
    if not os.path.exists(os.path.dirname(output_path)):
        os.makedirs(os.path.dirname(output_path))

    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    # Title
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, height - 50, "Task Delivery Report")

    # Username
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 100, f"Team Member: {username}")

    # Task description with wrapping
    c.drawString(50, height - 130, "Task Description:")
    wrapped_text = textwrap.wrap(task_description, width=90)
    y = height - 150
    for line in wrapped_text:
        c.drawString(70, y, line)
        y -= 15

    # Add image, if it exists and is valid
    if image_path and os.path.exists(image_path):
        try:
            img = utils.ImageReader(image_path)
            img_width, img_height = img.getSize()

            # Resize image to fit within a box
            max_width = 400
            max_height = 300
            ratio = min(max_width / img_width, max_height / img_height)
            img_width *= ratio
            img_height *= ratio

            # Check for enough space on page
            image_y = y - img_height - 20
            if image_y < 50:
                c.showPage()  # Create new page if not enough space
                image_y = height - img_height - 100

            c.drawImage(img, 50, image_y, width=img_width, height=img_height, preserveAspectRatio=True, mask='auto')
        except Exception as e:
            c.drawString(50, y - 20, f"[Image could not be loaded: {str(e)}]")

    c.save()
    return output_path
import streamlit as st
import os

def show_pdf_report(username):
    # Example: Show all PDF files for the user in the current directory
    for file in os.listdir():
        if file.endswith(".pdf") and file.startswith(username):
            with open(file, "rb") as f:
                st.download_button(f"Download {file}", f, file_name=file)
