# Technical Reference

## 🔧 Implementation Details

### InsuranceFormProcessor Class

**Location**: `../src/insurance_form_processor.py`

Note: This is an internal processing component used by the CLI entry point (`../run_processor.py`).
#### Constructor
```python
InsuranceFormProcessor(json_mapping_path: str)
```
- **Parameters**: Path to JSON mapping file
- **Returns**: Initialized processor instance
- **Raises**: FileNotFoundError if mapping file doesn't exist

#### Key Methods

##### process_document()
```python
process_document(input_path: str, output_path: str) -> int
```
- **Purpose**: Main processing pipeline for DOCX files
- **Parameters**: 
  - `input_path`: Path to input DOCX file
  - `output_path`: Path for output DOCX file
- **Returns**: Number of replacements made
- **Raises**: FileNotFoundError, Exception for processing errors

##### _load_mappings()
```python
_load_mappings(json_path: str) -> Dict[str, Dict[str, str]]
```
- **Purpose**: Load and convert JSON mappings to category structure
- **Returns**: Dictionary mapping categories to amount/premium mnemonics

## 🗂️ Data Structures

### JSON Mapping Format
```json
[
  {
    "fieldname": "Scheduled Personal Property Endorsement - Category - Field Type",
    "mnemonic": "<<MNEMONIC>>",
    "value": "$amount"
  }
]
```

### Internal Category Structure
```python
{
  "Category Name": {
    "mnemonic": {
      "amount": "<<AMOUNT_MNEMONIC>>",
      "premium": "<<PREMIUM_MNEMONIC>>"
    }
  }
}
```

## 🔍 Processing Algorithm

### Column Detection Logic
1. Parse table headers
2. Normalize text (lowercase, remove punctuation)
3. Match keywords:
   - "amount" + "insurance" → Amount column
   - "premium" → Premium column
   - "class" or "property" → Category column
   - "description" → Description column (for removal)

### Category Matching Logic
1. Extract category text from table cell
2. Normalize text using `_normalize_text()`
3. Tokenize both category text and mapping keys
4. Use subset matching: all tokens from mapping key must be in category text
5. Return first match found

### Replacement Process
1. Clear target cell content
2. Add new run with mnemonic text
3. Preserve cell formatting and structure

## ⚙️ Configuration

### File Paths (from project root)
- **Input**: `src/sample_input.docx`
- **Output**: `final_output.docx`
- **Mappings**: `src/mapping_data.json`

### Supported Table Structures
- 3 columns: Category | Amount | Premium
- 4 columns: Category | Description | Amount | Premium (any order)
- Multiple tables per document
- Various header naming conventions

## 🐛 Error Handling

### File Validation
- Input file existence check
- Mapping file validation
- Output path accessibility

### Processing Errors
- Malformed JSON handling
- Empty table handling
- Missing column graceful degradation

### Recovery Mechanisms
- Continue processing on individual table errors
- Detailed error reporting with context
- Graceful failure with useful error messages

---
*For usage examples and testing, see [TESTING_GUIDE.md](TESTING_GUIDE.md)*
