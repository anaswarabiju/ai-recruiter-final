try:
    from fpdf import FPDF
except ImportError:
    import subprocess
    import sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "fpdf"])
    from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=15)
pdf.cell(200, 10, txt="John Doe", ln=1, align='C')
pdf.set_font("Arial", size=12)
pdf.cell(200, 10, txt="Email: anaswara.ec2125@saintgits.org", ln=2, align='C')
pdf.cell(200, 10, txt="Phone: (555) 123-4567", ln=3, align='C')
pdf.ln(10)

pdf.set_font("Arial", size=14)
pdf.cell(200, 10, txt="Skills", ln=4, align='L')
pdf.set_font("Arial", size=12)
pdf.cell(200, 10, txt="Python, Machine Learning, React, Cloud Architecture, Flask, SQL", ln=5, align='L')

pdf.ln(10)
pdf.set_font("Arial", size=14)
pdf.cell(200, 10, txt="Experience", ln=6, align='L')
pdf.set_font("Arial", size=12)
pdf.multi_cell(0, 10, txt="Senior AI Engineer\n- Developed predictive algorithms using Python and Machine Learning.\n- Deployed scalable web applications using React and Cloud Architecture.\n- Highly motivated and actively looking for new opportunities.")

pdf.output("sample_resume.pdf")
print("Successfully generated sample_resume.pdf")
