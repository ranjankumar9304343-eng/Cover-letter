from fpdf import FPDF

def create_resume(data, path):   # ← ADD path
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", "B", 18)
    pdf.cell(200, 10, data['name'], ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.cell(200, 10, "Email: " + data['email'], ln=True)
    pdf.cell(200, 10, "Contact: " + data['contact'], ln=True)
    pdf.cell(200, 10, "LinkedIn: " + data['linkedin'], ln=True)
    pdf.cell(200, 10, "Github: " + data['github'], ln=True)

    pdf.ln(5)
    pdf.cell(200, 10, "Skills", ln=True)
    pdf.multi_cell(0, 8, data['skills'])

    pdf.ln(5)
    pdf.cell(200, 10, "Experience", ln=True)
    pdf.multi_cell(0, 8, data['experience'])

    pdf.output(path)   # ← USE path