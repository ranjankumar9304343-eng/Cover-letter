from fpdf import FPDF

def create_cover_letter(data, path):   # ← ADD path
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", "", 12)

    text = f"""
Dear Hiring Manager,

I am writing to apply for the position of {data['role']}.
I have skills in {data['skills']} and experience in {data['experience']}.

Sincerely,
{data['name']}
"""

    pdf.multi_cell(0, 10, text)

    pdf.output(path)   # ← USE path