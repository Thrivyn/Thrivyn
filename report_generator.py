from fpdf import FPDF

def generate_report(username, task_description, image_path, filename):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Task Report for {username}", ln=True, align="C")
    pdf.ln(10)
    pdf.multi_cell(0, 10, txt=f"Task Description:\n{task_description}")
    pdf.ln(10)
    if image_path:
        pdf.image(image_path, x=10, y=pdf.get_y(), w=100)
    pdf.output(filename)
    return filename