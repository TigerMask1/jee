"""
Professional PDF Formatter for JEE Preparation Notes
Uses ReportLab for high-quality PDF generation
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, black, blue
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, ListFlowable, ListItem
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

class JEEPDFFormatter:
    def __init__(self, filename, title, subject):
        self.filename = filename
        self.title = title
        self.subject = subject
        self.doc = SimpleDocTemplate(
            filename,
            pagesize=A4,
            rightMargin=0.75*inch,
            leftMargin=0.75*inch,
            topMargin=1*inch,
            bottomMargin=0.75*inch
        )
        self.story = []
        self.styles = self._create_styles()
    
    def _create_styles(self):
        """Create custom paragraph styles"""
        from reportlab.lib.styles import StyleSheet1
        styles = StyleSheet1()
        
        # Get base styles and only copy the ones we need
        base_styles = getSampleStyleSheet()
        base_needed = ['Normal', 'Heading1', 'Heading2', 'Heading3', 'Title', 'BodyText']
        for style_name in base_needed:
            if style_name in base_styles:
                styles.add(base_styles[style_name])
        
        # Title style
        styles.add(ParagraphStyle(
            name='ChapterTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=HexColor('#1a1a2e'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Section heading
        styles.add(ParagraphStyle(
            name='SectionHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=HexColor('#0f3460'),
            spaceAfter=12,
            spaceBefore=20,
            fontName='Helvetica-Bold'
        ))
        
        # Subsection
        styles.add(ParagraphStyle(
            name='SubSection',
            parent=styles['Heading3'],
            fontSize=13,
            textColor=HexColor('#16213e'),
            spaceAfter=10,
            spaceBefore=15,
            fontName='Helvetica-Bold'
        ))
        
        # Formula style
        styles.add(ParagraphStyle(
            name='Formula',
            parent=styles['Normal'],
            fontSize=11,
            textColor=HexColor('#c70039'),
            fontName='Courier-Bold',
            leftIndent=20,
            spaceAfter=8
        ))
        
        # Custom Definition style
        styles.add(ParagraphStyle(
            name='CustomDefinition',
            parent=styles['Normal'],
            fontSize=11,
            textColor=black,
            fontName='Helvetica',
            alignment=TA_JUSTIFY,
            spaceAfter=10
        ))
        
        # Important point
        styles.add(ParagraphStyle(
            name='Important',
            parent=styles['Normal'],
            fontSize=11,
            textColor=HexColor('#d62828'),
            fontName='Helvetica-Bold',
            leftIndent=15,
            spaceAfter=8
        ))
        
        # Question style
        styles.add(ParagraphStyle(
            name='Question',
            parent=styles['Normal'],
            fontSize=11,
            textColor=black,
            fontName='Helvetica',
            spaceAfter=10,
            spaceBefore=10
        ))
        
        return styles
    
    def add_title_page(self, chapter_name, category, topic_list):
        """Add title page for chapter"""
        # Main title
        self.story.append(Spacer(1, 0.5*inch))
        self.story.append(Paragraph(chapter_name, self.styles['ChapterTitle']))
        self.story.append(Spacer(1, 0.2*inch))
        
        # Category
        category_para = Paragraph(f"<i>{category}</i>", self.styles['Heading3'])
        self.story.append(category_para)
        self.story.append(Spacer(1, 0.3*inch))
        
        # Topics covered
        self.story.append(Paragraph("Topics Covered:", self.styles['SectionHeading']))
        for topic in topic_list:
            self.story.append(Paragraph(f"• {topic}", self.styles['Normal']))
        
        self.story.append(PageBreak())
    
    def add_table_of_contents(self):
        """Add table of contents"""
        self.story.append(Paragraph("Table of Contents", self.styles['ChapterTitle']))
        self.story.append(Spacer(1, 0.3*inch))
        
        toc_items = [
            "1. Concepts and Theory List",
            "2. One-Shot Revision Notes",
            "3. Problem Types and Practice Questions",
            "4. Formula Sheet",
            "5. To Be Remembered (TBR) Section",
            "6. Answer Key"
        ]
        
        for item in toc_items:
            self.story.append(Paragraph(item, self.styles['Normal']))
            self.story.append(Spacer(1, 8))
        
        self.story.append(PageBreak())
    
    def add_concept_section(self, concepts):
        """Add concepts and theory list section"""
        self.story.append(Paragraph("1. Concepts and Theory List", self.styles['SectionHeading']))
        self.story.append(Spacer(1, 0.2*inch))
        
        for i, concept in enumerate(concepts, 1):
            # Topic heading
            self.story.append(Paragraph(f"{i}. {concept['topic']}", self.styles['SubSection']))
            
            # Definition
            self.story.append(Paragraph("<b>Definition:</b>", self.styles['Normal']))
            self.story.append(Paragraph(concept['definition'], self.styles['CustomDefinition']))
            
            # Detailed explanation
            self.story.append(Paragraph("<b>Detailed Explanation:</b>", self.styles['Normal']))
            self.story.append(Paragraph(concept['explanation'], self.styles['CustomDefinition']))
            
            # Conditions and limitations
            if concept['conditions']:
                self.story.append(Paragraph("<b>Important Conditions:</b>", self.styles['Normal']))
                for condition in concept['conditions']:
                    self.story.append(Paragraph(f"• {condition}", self.styles['Normal']))
            
            # Applications
            if concept['applications']:
                self.story.append(Paragraph("<b>Real-World Applications:</b>", self.styles['Normal']))
                for app in concept['applications']:
                    self.story.append(Paragraph(f"• {app}", self.styles['Normal']))
            
            # Visualization tip
            self.story.append(Paragraph(f"<i>💡 Visualization: {concept['visualization']}</i>", self.styles['Normal']))
            
            self.story.append(Spacer(1, 0.2*inch))
        
        self.story.append(PageBreak())
    
    def add_oneshot_notes(self, notes):
        """Add one-shot revision notes"""
        self.story.append(Paragraph("2. One-Shot Revision Notes", self.styles['SectionHeading']))
        self.story.append(Spacer(1, 0.2*inch))
        
        # Key points
        self.story.append(Paragraph("Key Points:", self.styles['SubSection']))
        for point in notes['key_points']:
            self.story.append(Paragraph(f"✓ {point}", self.styles['Important']))
        
        self.story.append(Spacer(1, 0.2*inch))
        
        # Important derivations
        self.story.append(Paragraph("Important Derivations:", self.styles['SubSection']))
        for i, deriv in enumerate(notes['derivations'], 1):
            self.story.append(Paragraph(f"{i}. {deriv}", self.styles['Normal']))
        
        self.story.append(Spacer(1, 0.2*inch))
        
        # Formula highlights
        self.story.append(Paragraph("Essential Formulas:", self.styles['SubSection']))
        for formula in notes['formulas']:
            self.story.append(Paragraph(formula, self.styles['Formula']))
        
        self.story.append(Spacer(1, 0.2*inch))
        
        # Tricks and shortcuts
        self.story.append(Paragraph("Tricks and Shortcuts:", self.styles['SubSection']))
        for trick in notes['tricks']:
            self.story.append(Paragraph(f"→ {trick}", self.styles['Normal']))
        
        self.story.append(Spacer(1, 0.2*inch))
        
        # Common confusions
        self.story.append(Paragraph("Common Confusions (Avoid These!):", self.styles['SubSection']))
        for confusion in notes['common_confusions']:
            self.story.append(Paragraph(f"⚠ {confusion}", self.styles['Important']))
        
        self.story.append(PageBreak())
    
    def add_problems(self, problems):
        """Add problem sets"""
        self.story.append(Paragraph("3. Problem Types and Practice Questions", self.styles['SectionHeading']))
        self.story.append(Spacer(1, 0.2*inch))
        
        for problem in problems:
            # Problem type and concept tested
            self.story.append(Paragraph(f"<b>{problem['type']}</b>", self.styles['SubSection']))
            self.story.append(Paragraph(f"<i>Concept Tested: {problem['concept_tested']}</i>", self.styles['Normal']))
            self.story.append(Spacer(1, 8))
            
            # Question
            self.story.append(Paragraph(problem['question'], self.styles['Question']))
            
            # Options
            for option in problem['options']:
                self.story.append(Paragraph(option, self.styles['Normal']))
            
            self.story.append(Spacer(1, 0.15*inch))
        
        self.story.append(PageBreak())
    
    def add_formula_sheet(self, formula_data):
        """Add comprehensive formula sheet"""
        self.story.append(Paragraph("4. Formula Sheet", self.styles['SectionHeading']))
        self.story.append(Spacer(1, 0.2*inch))
        
        # Main formulas
        self.story.append(Paragraph("Key Formulas:", self.styles['SubSection']))
        for formula in formula_data['formulas']:
            self.story.append(Paragraph(formula, self.styles['Formula']))
        
        self.story.append(Spacer(1, 0.2*inch))
        
        # Dimensional formulas
        self.story.append(Paragraph("Dimensional Formulas:", self.styles['SubSection']))
        for dim in formula_data['dimensional_formulas']:
            self.story.append(Paragraph(dim, self.styles['Formula']))
        
        self.story.append(Spacer(1, 0.2*inch))
        
        # Constants
        self.story.append(Paragraph("Important Constants:", self.styles['SubSection']))
        for const in formula_data['constants']:
            self.story.append(Paragraph(const, self.styles['Formula']))
        
        self.story.append(PageBreak())
    
    def add_tbr_section(self, tbr):
        """Add To Be Remembered section"""
        self.story.append(Paragraph("5. To Be Remembered (TBR)", self.styles['SectionHeading']))
        self.story.append(Spacer(1, 0.2*inch))
        
        # Common traps
        self.story.append(Paragraph("⚠ Common Traps:", self.styles['SubSection']))
        for trap in tbr['common_traps']:
            self.story.append(Paragraph(f"• {trap}", self.styles['Important']))
        
        self.story.append(Spacer(1, 0.15*inch))
        
        # Exceptions
        self.story.append(Paragraph("⚠ Important Exceptions:", self.styles['SubSection']))
        for exc in tbr['exceptions']:
            self.story.append(Paragraph(f"• {exc}", self.styles['Important']))
        
        self.story.append(Spacer(1, 0.15*inch))
        
        # Memory aids
        self.story.append(Paragraph("💡 Memory Aids:", self.styles['SubSection']))
        for aid in tbr['memory_aids']:
            self.story.append(Paragraph(f"• {aid}", self.styles['Normal']))
        
        self.story.append(Spacer(1, 0.15*inch))
        
        # Quick reminders
        self.story.append(Paragraph("📌 Quick Reminders:", self.styles['SubSection']))
        for reminder in tbr['quick_reminders']:
            self.story.append(Paragraph(f"• {reminder}", self.styles['Normal']))
        
        self.story.append(PageBreak())
    
    def add_answer_key(self, problems):
        """Add answer key"""
        self.story.append(Paragraph("6. Answer Key", self.styles['SectionHeading']))
        self.story.append(Spacer(1, 0.2*inch))
        
        for problem in problems:
            answer_text = f"Q{problem['number']}. Correct Answer: ({problem['correct_answer']})"
            self.story.append(Paragraph(answer_text, self.styles['Normal']))
            self.story.append(Paragraph(f"<i>{problem['explanation']}</i>", self.styles['Normal']))
            self.story.append(Spacer(1, 10))
    
    def build(self):
        """Build the PDF"""
        self.doc.build(self.story)
        print(f"✓ PDF generated: {self.filename}")
