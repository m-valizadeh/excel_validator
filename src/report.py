
from fpdf import FPDF

def pdf_report(path, stats, issues_df):
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font('Arial', size=16)
    pdf.cell(0, 10, 'Excel Validation Summary', ln=True)

    pdf.set_font('Arial', size=12)
    pdf.cell(0, 10, f"Total Rows: {stats['rows']}", ln=True)
    pdf.cell(0, 10, f"Total Issues: {stats['issues']}", ln=True)
    pdf.ln(5)

    pdf.set_font('Arial', size=10)
    pdf.multi_cell(0, 5, issues_df.to_string())

    pdf.output(path)
