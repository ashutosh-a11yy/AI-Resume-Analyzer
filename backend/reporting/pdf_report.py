import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from config.settings import Settings

class PDFReportGenerator:
    def __init__(self):
        Settings.ensure_dirs()

    def generate_report(self, analysis_data: Dict, candidate_name: str, report_id: int) -> str:
        filename = f"report_{report_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(Settings.REPORTS_DIR, filename)

        doc = SimpleDocTemplate(filepath, pagesize=A4,
                                rightMargin=0.75*inch, leftMargin=0.75*inch,
                                topMargin=1*inch, bottomMargin=1*inch)
        styles = getSampleStyleSheet()
        story = []

        # Title
        title_style = ParagraphStyle('Title', parent=styles['Title'],
                                     fontSize=22, textColor=colors.HexColor('#1a1a2e'),
                                     spaceAfter=6, alignment=TA_CENTER)
        story.append(Paragraph("AI Resume Analysis Report", title_style))
        story.append(Paragraph(f"Candidate: {candidate_name}", styles['Normal']))
        story.append(Paragraph(f"Date: {datetime.now().strftime('%B %d, %Y')}", styles['Normal']))
        story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#6c63ff')))
        story.append(Spacer(1, 0.2*inch))

        # ATS Score
        score = analysis_data.get('ats_score', 0)
        grade = analysis_data.get('ats_grade', 'N/A')
        score_data = [['ATS Score', 'Grade', 'Completeness'],
                      [f"{score}%", grade, f"{analysis_data.get('resume_completeness', 0)}%"]]
        t = Table(score_data, colWidths=[2*inch, 2*inch, 2*inch])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#6c63ff')),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('FONTSIZE', (0,0), (-1,0), 13),
            ('FONTSIZE', (0,1), (-1,1), 20),
            ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#f0f0ff'), colors.white]),
            ('BOX', (0,0), (-1,-1), 1, colors.grey),
        ]))
        story.append(t)
        story.append(Spacer(1, 0.2*inch))

        # Suggestions
        story.append(Paragraph("💡 Improvement Suggestions", styles['Heading2']))
        suggestions = analysis_data.get('improvement_suggestions', [])
        for s in suggestions[:8]:
            story.append(Paragraph(f"• {s}", styles['Normal']))
        story.append(Spacer(1, 0.15*inch))

        # Missing sections
        missing = analysis_data.get('missing_sections', [])
        if missing:
            story.append(Paragraph("⚠️ Missing Sections", styles['Heading2']))
            for m in missing:
                story.append(Paragraph(f"• {m}", styles['Normal']))

        doc.build(story)
        return filepath

# Fix missing import
from typing import Dict