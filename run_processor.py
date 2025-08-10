#!/usr/bin/env python3
"""
Project 1 - Insurance Form DOCX Processor
Main Entry Point

This is the main entry point for the insurance form processor project.
It imports and runs the processor from the src directory.
"""

import sys
import os
from pathlib import Path

# Add src directory to Python path
project_root = Path(__file__).parent
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

# Import the processor
from insurance_form_processor import InsuranceFormProcessor


def main():
    """Main function to run the insurance form processor."""
    
    # Configuration - paths relative to src directory
    input_file = src_path / "sample_input.docx"
    output_file = project_root / "final_output.docx"
    mapping_file = src_path / "mapping_data.json"
    
    print("🏥 Insurance Form DOCX Processor")
    print("=" * 40)
    print(f"Project Root: {project_root}")
    print(f"Input File: {input_file}")
    print(f"Output File: {output_file}")
    print(f"Mapping File: {mapping_file}")
    print("=" * 40)
    
    try:
        # Validate input files exist
        if not input_file.exists():
            raise FileNotFoundError(f"Input file not found: {input_file}")
        if not mapping_file.exists():
            raise FileNotFoundError(f"Mapping file not found: {mapping_file}")
        
        # Process the document
        processor = InsuranceFormProcessor(str(mapping_file))
        total_replacements = processor.process_document(str(input_file), str(output_file))
        
        # Report results
        print(f"\n{'='*50}")
        print(f"✅ PROCESSING COMPLETE")
        print(f"{'='*50}")
        print(f"Total replacements made: {total_replacements}")
        print(f"Output saved to: {output_file}")
        
        return 0
        
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        return 1
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    exit(main())
