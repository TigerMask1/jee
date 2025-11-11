"""
Main PDF Generation Script for JEE Preparation Notes
Generates all Physics and Chemistry chapter PDFs in batch mode
"""

import os
import sys
from chapter_definitions import get_all_chapters, get_chapter_count
from content_generator import ContentGenerator
from pdf_formatter import JEEPDFFormatter
from datetime import datetime

def create_output_folders():
    """Create organized output folder structure"""
    folders = [
        'output',
        'output/Physics',
        'output/Chemistry',
        'output/Index'
    ]
    
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
    
    print("✓ Output folders created")

def generate_chapter_pdf(chapter, subject, content_gen):
    """Generate PDF for a single chapter"""
    try:
        # Prepare filename
        safe_name = chapter['name'].replace('/', '-').replace(' ', '_')
        filename = f"output/{subject}/{chapter['id']}_{safe_name}.pdf"
        
        # Create PDF formatter
        pdf = JEEPDFFormatter(
            filename=filename,
            title=chapter['name'],
            subject=subject
        )
        
        # Add title page
        pdf.add_title_page(
            chapter_name=chapter['name'],
            category=chapter['category'],
            topic_list=chapter['topics']
        )
        
        # Add table of contents
        pdf.add_table_of_contents()
        
        # Generate and add concept list
        print(f"  - Generating concept list...")
        concepts = content_gen.generate_concept_list(chapter)
        pdf.add_concept_section(concepts)
        
        # Generate and add one-shot notes
        print(f"  - Generating one-shot notes...")
        oneshot_notes = content_gen.generate_oneshot_notes(chapter)
        pdf.add_oneshot_notes(oneshot_notes)
        
        # Generate and add problems
        print(f"  - Generating practice problems...")
        problems = content_gen.generate_problems(chapter)
        pdf.add_problems(problems)
        
        # Generate and add formula sheet
        print(f"  - Generating formula sheet...")
        formula_sheet = content_gen.generate_formula_sheet(chapter)
        pdf.add_formula_sheet(formula_sheet)
        
        # Generate and add TBR section
        print(f"  - Generating TBR section...")
        tbr = content_gen.generate_tbr_section(chapter)
        pdf.add_tbr_section(tbr)
        
        # Add answer key
        print(f"  - Adding answer key...")
        pdf.add_answer_key(problems)
        
        # Build PDF
        pdf.build()
        
        return True
    except Exception as e:
        print(f"  ✗ Error generating PDF: {str(e)}")
        return False

def generate_index_pdf(subject, chapters):
    """Generate index PDF for a subject"""
    filename = f"output/Index/{subject}_Index.pdf"
    
    pdf = JEEPDFFormatter(
        filename=filename,
        title=f"{subject} - Complete Chapter Index",
        subject=subject
    )
    
    # Title
    from reportlab.platypus import Spacer, Paragraph, PageBreak
    pdf.story.append(Spacer(1, 0.5*pdf.doc.height/8))
    pdf.story.append(Paragraph(f"JEE {subject} Preparation", pdf.styles['ChapterTitle']))
    pdf.story.append(Paragraph("Complete Chapter Index", pdf.styles['SectionHeading']))
    pdf.story.append(Spacer(1, 0.3*pdf.doc.height/8))
    
    # Group by category
    categories = {}
    for chapter in chapters:
        cat = chapter['category']
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(chapter)
    
    # Add chapters by category
    for category, chaps in categories.items():
        pdf.story.append(Paragraph(category, pdf.styles['SectionHeading']))
        pdf.story.append(Spacer(1, 12))
        
        for chap in chaps:
            pdf.story.append(Paragraph(f"• {chap['name']}", pdf.styles['Normal']))
            pdf.story.append(Spacer(1, 6))
        
        pdf.story.append(Spacer(1, 20))
    
    # Build
    pdf.build()
    print(f"✓ Index PDF generated: {filename}")

def generate_all_pdfs():
    """Main function to generate all PDFs"""
    print("=" * 70)
    print("JEE PREPARATION NOTES - BATCH PDF GENERATOR")
    print("=" * 70)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Create output folders
    create_output_folders()
    
    # Get all chapters
    all_chapters = get_all_chapters()
    chapter_counts = get_chapter_count()
    
    print(f"\nTotal chapters to generate:")
    print(f"  Physics: {chapter_counts['Physics']} chapters")
    print(f"  Chemistry: {chapter_counts['Chemistry']} chapters")
    print(f"  Total: {chapter_counts['Total']} chapters")
    print()
    
    # Initialize content generator
    content_gen = ContentGenerator()
    
    # Generate Physics PDFs
    print("\n" + "=" * 70)
    print("GENERATING PHYSICS CHAPTERS")
    print("=" * 70)
    
    physics_success = 0
    for i, chapter in enumerate(all_chapters['Physics'], 1):
        print(f"\n[{i}/{chapter_counts['Physics']}] Generating: {chapter['name']}")
        if generate_chapter_pdf(chapter, 'Physics', content_gen):
            physics_success += 1
    
    # Generate Chemistry PDFs
    print("\n" + "=" * 70)
    print("GENERATING CHEMISTRY CHAPTERS")
    print("=" * 70)
    
    chemistry_success = 0
    for i, chapter in enumerate(all_chapters['Chemistry'], 1):
        print(f"\n[{i}/{chapter_counts['Chemistry']}] Generating: {chapter['name']}")
        if generate_chapter_pdf(chapter, 'Chemistry', content_gen):
            chemistry_success += 1
    
    # Generate index PDFs
    print("\n" + "=" * 70)
    print("GENERATING INDEX FILES")
    print("=" * 70)
    
    generate_index_pdf('Physics', all_chapters['Physics'])
    generate_index_pdf('Chemistry', all_chapters['Chemistry'])
    
    # Summary
    print("\n" + "=" * 70)
    print("GENERATION COMPLETE")
    print("=" * 70)
    print(f"Physics PDFs generated: {physics_success}/{chapter_counts['Physics']}")
    print(f"Chemistry PDFs generated: {chemistry_success}/{chapter_counts['Chemistry']}")
    print(f"Total PDFs generated: {physics_success + chemistry_success + 2}/{chapter_counts['Total'] + 2}")
    print(f"\nAll PDFs saved in: ./output/")
    print(f"Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)

if __name__ == "__main__":
    generate_all_pdfs()
