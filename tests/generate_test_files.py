#!/usr/bin/env python3
"""
Test DOCX Generator for Insurance Form Processor
Creates alternative input files for testing the processor's robustness.
"""

from docx import Document
from docx.shared import Inches
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT


def create_test_docx_variant1():
    """Create a test DOCX with different structure - 4 columns with Description at the end."""
    doc = Document()
    
    # Add title
    title = doc.add_heading('Personal Property Schedule - Test Variant 1', 0)
    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    
    # Add some introductory text
    doc.add_paragraph('This is a test document with Description column at the end.')
    
    # Create table with 4 columns
    table = doc.add_table(rows=1, cols=4)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Set headers
    headers = ['Class of Personal Property', 'Amount of Insurance', 'Premium', 'Description']
    header_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        header_cells[i].text = header
        # Make headers bold
        for paragraph in header_cells[i].paragraphs:
            for run in paragraph.runs:
                run.bold = True
    
    # Test data - subset of categories with different values
    test_data = [
        ('Antiques', '$500', '$50', 'Rare collectible items including vintage furniture'),
        ('Fine Arts', '$1200', '$120', 'Paintings and sculptures as scheduled'),
        ('Jewelry', '$800', '$80', 'Precious stones and metals as listed'),
        ('Musical Instruments (professional)', '$2000', '$200', 'Professional grade instruments for performance'),
        ('Sports Equipment', '$300', '$30', 'Golf clubs, tennis rackets, and related gear'),
        ('Collectibles', '$600', '$60', 'Rare coins, stamps, and trading cards'),
    ]
    
    # Add data rows
    for category, amount, premium, description in test_data:
        row_cells = table.add_row().cells
        row_cells[0].text = category
        row_cells[1].text = amount
        row_cells[2].text = premium
        row_cells[3].text = description
    
    # Save the document
    doc.save('test_input_variant1.docx')
    print("Created: test_input_variant1.docx (Description column at end)")


def create_test_docx_variant2():
    """Create a test DOCX with Description in the middle."""
    doc = Document()
    
    # Add title
    title = doc.add_heading('Insurance Property Coverage - Test Variant 2', 0)
    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    
    # Add some text
    doc.add_paragraph('Test document with Description column in the middle position.')
    
    # Create table with 4 columns - Description in middle
    table = doc.add_table(rows=1, cols=4)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Set headers with Description in position 2
    headers = ['Property Class', 'Description', 'Amount of Insurance', 'Premium']
    header_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        header_cells[i].text = header
        for paragraph in header_cells[i].paragraphs:
            for run in paragraph.runs:
                run.bold = True
    
    # Different test data
    test_data = [
        ('Bicycles', 'Mountain bikes and road bikes with accessories', '$450', '$45'),
        ('Cameras and Equipment', 'Professional cameras, lenses, and related gear', '$1500', '$150'),
        ('Furs', 'Fur coats and garments as scheduled', '$900', '$90'),
        ('Silverware', 'Sterling silver flatware and serving pieces', '$700', '$70'),
        ('Guns', 'Collectible firearms and hunting equipment', '$1100', '$110'),
    ]
    
    # Add data rows
    for category, description, amount, premium in test_data:
        row_cells = table.add_row().cells
        row_cells[0].text = category
        row_cells[1].text = description
        row_cells[2].text = amount
        row_cells[3].text = premium
    
    doc.save('test_input_variant2.docx')
    print("Created: test_input_variant2.docx (Description column in middle)")


def create_test_docx_variant3():
    """Create a test DOCX with multiple tables."""
    doc = Document()
    
    # Add title
    title = doc.add_heading('Multi-Table Insurance Form - Test Variant 3', 0)
    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    
    # First table
    doc.add_heading('Section A: High-Value Items', level=2)
    table1 = doc.add_table(rows=1, cols=3)
    table1.style = 'Table Grid'
    
    headers1 = ['Class of Personal Property', 'Amount of Insurance', 'Premium']
    header_cells1 = table1.rows[0].cells
    for i, header in enumerate(headers1):
        header_cells1[i].text = header
        for paragraph in header_cells1[i].paragraphs:
            for run in paragraph.runs:
                run.bold = True
    
    data1 = [
        ('Antiques', '$2000', '$200'),
        ('Fine Arts', '$3000', '$300'),
        ('Jewelry', '$1500', '$150'),
    ]
    
    for category, amount, premium in data1:
        row_cells = table1.add_row().cells
        row_cells[0].text = category
        row_cells[1].text = amount
        row_cells[2].text = premium
    
    # Add space
    doc.add_paragraph()
    
    # Second table with Description column
    doc.add_heading('Section B: Standard Items', level=2)
    table2 = doc.add_table(rows=1, cols=4)
    table2.style = 'Table Grid'
    
    headers2 = ['Class of Personal Property', 'Description', 'Amount of Insurance', 'Premium']
    header_cells2 = table2.rows[0].cells
    for i, header in enumerate(headers2):
        header_cells2[i].text = header
        for paragraph in header_cells2[i].paragraphs:
            for run in paragraph.runs:
                run.bold = True
    
    data2 = [
        ('Bicycles', 'Standard bicycles and accessories', '$400', '$40'),
        ('Sports Equipment', 'General sports and recreation equipment', '$300', '$30'),
        ('Musical Instruments', 'Non-professional instruments', '$600', '$60'),
    ]
    
    for category, description, amount, premium in data2:
        row_cells = table2.add_row().cells
        row_cells[0].text = category
        row_cells[1].text = description
        row_cells[2].text = amount
        row_cells[3].text = premium
    
    doc.save('test_input_variant3.docx')
    print("Created: test_input_variant3.docx (Multiple tables)")


def create_test_docx_variant4():
    """Create a test DOCX with no Description column (already clean)."""
    doc = Document()
    
    # Add title
    title = doc.add_heading('Clean Insurance Form - Test Variant 4', 0)
    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    
    doc.add_paragraph('This form has no Description column to test processor with clean input.')
    
    # Create table with only 3 columns
    table = doc.add_table(rows=1, cols=3)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Set headers
    headers = ['Class of Personal Property', 'Amount of Insurance', 'Premium']
    header_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        header_cells[i].text = header
        for paragraph in header_cells[i].paragraphs:
            for run in paragraph.runs:
                run.bold = True
    
    # Test data
    test_data = [
        ('Stamps', '$250', '$25'),
        ('Coins', '$400', '$40'),
        ('Cameras', '$800', '$80'),
        ('Golfer\'s Equipment', '$350', '$35'),
        ('Other Sports Equipment', '$200', '$20'),
    ]
    
    # Add data rows
    for category, amount, premium in test_data:
        row_cells = table.add_row().cells
        row_cells[0].text = category
        row_cells[1].text = amount
        row_cells[2].text = premium
    
    doc.save('test_input_variant4.docx')
    print("Created: test_input_variant4.docx (No Description column)")


def main():
    """Generate all test variants."""
    print("Generating test DOCX variants for insurance form processor...")
    print("=" * 60)
    
    create_test_docx_variant1()
    create_test_docx_variant2()
    create_test_docx_variant3()
    create_test_docx_variant4()
    
    print("\n" + "=" * 60)
    print("Test files generated successfully!")
    print("\nTo test with these files, modify the INPUT_FILE variable in")
    print("insurance_form_processor.py to use any of these test files:")
    print("- test_input_variant1.docx")
    print("- test_input_variant2.docx")
    print("- test_input_variant3.docx")
    print("- test_input_variant4.docx")


if __name__ == "__main__":
    main()
