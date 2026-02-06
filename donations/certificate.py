"""
Certificate generation module for tree donations.
Generates professional PDF certificates for donors.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from io import BytesIO
from datetime import datetime


def generate_certificate_pdf(donation):
    """
    Generate a PDF certificate for a tree donation.
    
    Args:
        donation: Donation model instance with donor details
        
    Returns:
        BytesIO object containing PDF data (can be returned as file download)
    """
    
    # Create PDF in memory (BytesIO)
    pdf_buffer = BytesIO()
    
    # Create document with letter size (8.5" x 11")
    doc = SimpleDocTemplate(
        pdf_buffer,
        pagesize=letter,
        rightMargin=0.5*inch,
        leftMargin=0.5*inch,
        topMargin=0.5*inch,
        bottomMargin=0.5*inch,
    )
    
    # Create style sheet
    styles = getSampleStyleSheet()
    
    # Custom styles for certificate
    title_style = ParagraphStyle(
        'CertificateTitle',
        parent=styles['Heading1'],
        fontSize=36,
        textColor='#1a5c1a',  # Green color
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
    )
    
    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor='#333333',
        spaceAfter=24,
        alignment=TA_CENTER,
        fontName='Helvetica',
    )
    
    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontSize=12,
        textColor='#333333',
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica',
        leading=16,
    )
    
    donor_style = ParagraphStyle(
        'Donor',
        parent=styles['Normal'],
        fontSize=16,
        textColor='#1a5c1a',
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
    )
    
    details_style = ParagraphStyle(
        'Details',
        parent=styles['Normal'],
        fontSize=11,
        textColor='#555555',
        spaceAfter=10,
        alignment=TA_CENTER,
        fontName='Helvetica',
    )
    
    # Build document content
    story = []
    
    # Add some top spacing
    story.append(Spacer(1, 0.3*inch))
    
    # Title
    story.append(Paragraph("🌳 Certificate of Plantation 🌳", title_style))
    
    # Subtitle
    story.append(Paragraph("Green Campus & Community Initiative", subtitle_style))
    
    # Top decorative line
    story.append(Spacer(1, 0.2*inch))
    
    # Main certificate text
    certificate_text = (
        "This Certifies That"
    )
    story.append(Paragraph(certificate_text, body_style))
    story.append(Spacer(1, 0.15*inch))
    
    # Donor name
    story.append(Paragraph(donation.donor_name, donor_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Certificate body
    certificate_message = (
        "has generously donated and sponsored the planting of trees "
        "as part of our Green Campus & Community initiative. "
        "This donation contributes to a greener, healthier environment for all."
    )
    story.append(Paragraph(certificate_message, body_style))
    story.append(Spacer(1, 0.25*inch))
    
    # Tree details
    tree_info = (
        f"<b>Trees Planted:</b> {donation.number_of_trees} {donation.tree_type} tree{'s' if donation.number_of_trees > 1 else ''}"
    )
    story.append(Paragraph(tree_info, details_style))
    
    location_info = (
        f"<b>Location:</b> {donation.location.name if donation.location else 'To be determined'}"
    )
    story.append(Paragraph(location_info, details_style))
    
    # Donation date
    donation_date = donation.donated_at.strftime("%B %d, %Y")
    date_info = (
        f"<b>Date of Donation:</b> {donation_date}"
    )
    story.append(Paragraph(date_info, details_style))
    
    story.append(Spacer(1, 0.3*inch))
    
    # Closing message
    closing_text = (
        "Thank you for your commitment to environmental sustainability. "
        "Together, we are planting a greener future."
    )
    closing_style = ParagraphStyle(
        'Closing',
        parent=styles['Normal'],
        fontSize=10,
        textColor='#666666',
        spaceAfter=8,
        alignment=TA_CENTER,
        fontName='Helvetica-Oblique',
    )
    story.append(Paragraph(closing_text, closing_style))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Certificate number
    cert_number = f"Certificate ID: GC-{donation.id:06d}"
    cert_style = ParagraphStyle(
        'CertNumber',
        parent=styles['Normal'],
        fontSize=8,
        textColor='#999999',
        alignment=TA_CENTER,
        fontName='Helvetica',
    )
    story.append(Paragraph(cert_number, cert_style))
    
    # Build PDF
    doc.build(story)
    
    # Get PDF data
    pdf_buffer.seek(0)
    return pdf_buffer
