# util/pdf_report.py
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import os

def generate_pdf(year, co2, sea, pred, city):
    file_path = "Climate_Report.pdf"
    
    doc = SimpleDocTemplate(file_path)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph(f"🌍 Executive Climate Predictive Report: {city.upper()}", styles["Title"]))
    elements.append(Spacer(1, 20))

    elements.append(Paragraph(f"<b>Target Evaluated Year:</b> {year}", styles["Normal"]))
    elements.append(Paragraph(f"<b>Modeled Atmospheric CO2 Concentration:</b> {co2:.1f} ppm", styles["Normal"]))
    elements.append(Paragraph(f"<b>Modeled Sea Level Delta:</b> {sea:.2f} meters", styles["Normal"]))
    elements.append(Paragraph(f"<b>Machine Learning Predicted Base Temperature:</b> {pred:.2f}°C", styles["Normal"]))

    elements.append(Spacer(1, 25))
    elements.append(Paragraph("<b>System Architecture Log:</b> This document was dynamically compiled via an automated analytics data engine using a Random Forest regression pipeline module.", styles["Italic"]))

    doc.build(elements)
    return file_path