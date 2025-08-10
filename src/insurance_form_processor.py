#!/usr/bin/env python3
"""
Project 1 - Insurance Form DOCX Processor
==========================================

This script processes insurance form DOCX files by:
1. Reading field mappings from JSON
2. Replacing field values with mnemonics in specific table columns
3. Removing Description columns
4. Preserving document formatting

Author: Data Science Team
Date: August 2025
"""

import json
import re
from typing import Dict, List
from pathlib import Path
from docx import Document
from docx.table import Table, _Cell


class InsuranceFormProcessor:
    """Main class for processing insurance form DOCX files."""
    
    def __init__(self, json_mapping_path: str):
        """
        Initialize the processor with mapping data.
        
        Args:
            json_mapping_path (str): Path to JSON file containing field mappings
        """
        self.mappings = self._load_mappings(json_mapping_path)
    
    def _load_mappings(self, json_path: str) -> Dict[str, Dict[str, str]]:
        """
        Load the JSON mapping file and convert to category-based structure.
        
        Args:
            json_path (str): Path to JSON mapping file
            
        Returns:
            Dict mapping category names to their amount and premium mnemonics
        """
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        categories = {}
        
        for entry in data:
            fieldname = entry["fieldname"]
            mnemonic = entry["mnemonic"]
            
            # Extract category from fieldname (format: "... - Category - Field Type")
            parts = fieldname.split(" - ")
            if len(parts) >= 3:
                category = parts[1].strip()
                field_type = parts[2].strip()
                
                if category not in categories:
                    categories[category] = {"mnemonic": {}}
                
                if "Amount of Insurance" in field_type:
                    categories[category]["mnemonic"]["amount"] = mnemonic
                elif "Premium" in field_type:
                    categories[category]["mnemonic"]["premium"] = mnemonic
        
        return categories
    
    @staticmethod
    def _normalize_text(text: str) -> str:
        """
        Normalize text for comparison by removing punctuation and converting to lowercase.
        
        Args:
            text (str): Text to normalize
            
        Returns:
            str: Normalized text
        """
        if not text:
            return ""
        # Remove non-alphanumeric characters except spaces
        cleaned = re.sub(r'[^\w\s]', ' ', text.lower())
        # Normalize whitespace
        return ' '.join(cleaned.split())
    
    @staticmethod
    def _contains_all_tokens(haystack: str, phrase: str) -> bool:
        """
        Check if haystack contains all tokens from phrase.
        
        Args:
            haystack (str): Text to search in
            phrase (str): Phrase to search for
            
        Returns:
            bool: True if all tokens found
        """
        if not phrase or not haystack:
            return False
        
        haystack_tokens = set(InsuranceFormProcessor._normalize_text(haystack).split())
        phrase_tokens = set(InsuranceFormProcessor._normalize_text(phrase).split())
        
        return phrase_tokens.issubset(haystack_tokens)
    
    @staticmethod
    def _clear_cell_content(cell: _Cell):
        """
        Clear all content from a cell while preserving structure.
        
        Args:
            cell (_Cell): Cell to clear
        """
        for paragraph in list(cell.paragraphs):
            for run in list(paragraph.runs):
                run.text = ""
            # Keep at least one empty paragraph
            if not paragraph.runs:
                paragraph.add_run("")
    
    def _remove_description_column(self, table: Table) -> None:
        """
        Remove Description column from table.
        
        Args:
            table (Table): Table to process
        """
        rows = list(table.rows)
        if not rows:
            return
            
        # Find Description column or empty column
        header_row = rows[0]
        desc_col_idx = None
        
        for col_idx, cell in enumerate(header_row.cells):
            cell_text = self._normalize_text(cell.text)
            if "description" in cell_text or cell_text.strip() == "":
                desc_col_idx = col_idx
                break
        
        if desc_col_idx is not None:
            print(f"Removing column at index {desc_col_idx}")
            # Remove the column from all rows
            for row in rows:
                if desc_col_idx < len(row.cells):
                    cell = row.cells[desc_col_idx]
                    cell._tc.getparent().remove(cell._tc)
    
    def _process_table(self, table: Table) -> int:
        """
        Process a single table by replacing values with mnemonics.
        
        Args:
            table (Table): Table to process
            
        Returns:
            int: Number of replacements made
        """
        rows = list(table.rows)
        if not rows:
            return 0
        
        replacements = 0
        header_row = rows[0]
        
        # Map column headers to indices
        col_map = {}
        for col_idx, cell in enumerate(header_row.cells):
            header_text = self._normalize_text(cell.text)
            
            if "amount" in header_text and "insurance" in header_text:
                col_map['amount'] = col_idx
            elif "premium" in header_text:
                col_map['premium'] = col_idx
            elif "class" in header_text or "property" in header_text:
                col_map['category'] = col_idx
        
        print(f"Column mapping: {col_map}")
        
        # Process each data row
        for row_idx, row in enumerate(rows[1:], 1):
            if 'category' not in col_map or col_map['category'] >= len(row.cells):
                continue
                
            category_cell = row.cells[col_map['category']]
            category_text = self._normalize_text(category_cell.text)
            
            # Find matching category in mappings
            matched_category = None
            for category_key in self.mappings.keys():
                if self._contains_all_tokens(category_text, category_key):
                    matched_category = category_key
                    break
            
            if not matched_category:
                continue
                
            print(f"Matched category: '{matched_category}'")
            entry = self.mappings[matched_category]
            
            # Replace Amount column
            if 'amount' in col_map and col_map['amount'] < len(row.cells):
                amount_cell = row.cells[col_map['amount']]
                self._clear_cell_content(amount_cell)
                if amount_cell.paragraphs:
                    amount_cell.paragraphs[0].add_run(entry["mnemonic"]["amount"])
                    replacements += 1
            
            # Replace Premium column
            if 'premium' in col_map and col_map['premium'] < len(row.cells):
                premium_cell = row.cells[col_map['premium']]
                self._clear_cell_content(premium_cell)
                if premium_cell.paragraphs:
                    premium_cell.paragraphs[0].add_run(entry["mnemonic"]["premium"])
                    replacements += 1
        
        return replacements
    
    def process_document(self, input_path: str, output_path: str) -> int:
        """
        Process the DOCX document by replacing values with mnemonics.
        
        Args:
            input_path (str): Path to input DOCX file
            output_path (str): Path to save output DOCX file
            
        Returns:
            int: Total number of replacements made
        """
        print(f"Processing document: {input_path}")
        
        # Load document
        doc = Document(input_path)
        total_replacements = 0
        
        # Process all tables
        for table_idx, table in enumerate(doc.tables):
            print(f"\nProcessing table {table_idx + 1}")
            
            # Remove Description column first
            self._remove_description_column(table)
            
            # Process table content
            table_replacements = self._process_table(table)
            total_replacements += table_replacements
            print(f"Table {table_idx + 1}: {table_replacements} replacements")
        
        # Save processed document
        doc.save(output_path)
        print(f"\nOutput saved to: {output_path}")
        
        return total_replacements


def main():
    """Main function to run the insurance form processor."""
    
    # Configuration
    INPUT_FILE = "sample_input.docx"
    OUTPUT_FILE = "final_output.docx"
    MAPPING_FILE = "mapping_data.json"
    
    try:
        # Validate input files exist
        if not Path(INPUT_FILE).exists():
            raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")
        if not Path(MAPPING_FILE).exists():
            raise FileNotFoundError(f"Mapping file not found: {MAPPING_FILE}")
        
        # Process the document
        processor = InsuranceFormProcessor(MAPPING_FILE)
        total_replacements = processor.process_document(INPUT_FILE, OUTPUT_FILE)
        
        # Report results
        print(f"\n{'='*50}")
        print(f"PROCESSING COMPLETE")
        print(f"{'='*50}")
        print(f"Total replacements made: {total_replacements}")
        print(f"Input file: {INPUT_FILE}")
        print(f"Output file: {OUTPUT_FILE}")
        print(f"Mapping file: {MAPPING_FILE}")
        
        return 0
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    exit(main())
