#!/usr/bin/env python3
"""
Test Runner for Insurance Form Processor
Updated for new project structure.
"""

import sys
import os
from pathlib import Path

# Add src directory to Python path
project_root = Path(__file__).parent.parent
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

from insurance_form_processor import InsuranceFormProcessor


def test_processor_variant(input_file: str, variant_name: str):
    """
    Test the processor with a specific input variant.
    
    Args:
        input_file (str): Path to input DOCX file
        variant_name (str): Name of the test variant
    """
    print(f"\n{'='*60}")
    print(f"TESTING: {variant_name}")
    print(f"{'='*60}")
    
    if not Path(input_file).exists():
        print(f"❌ ERROR: {input_file} not found!")
        return False
    
    # Create output filename
    output_file = f"output_{variant_name.lower().replace(' ', '_')}.docx"
    
    try:
        # Initialize processor
        processor = InsuranceFormProcessor("mapping_data.json")
        
        # Process the document
        replacements = processor.process_document(input_file, output_file)
        
        print(f"\n✅ SUCCESS: {variant_name}")
        print(f"   Input: {input_file}")
        print(f"   Output: {output_file}")
        print(f"   Replacements: {replacements}")
        
        return True
        
    except Exception as e:
        print(f"❌ FAILED: {variant_name}")
        print(f"   Error: {str(e)}")
        return False


def run_all_tests():
    """Run tests on all available test variants."""
    print("🧪 INSURANCE FORM PROCESSOR - COMPREHENSIVE TESTING")
    print("=" * 70)
    
    # Define test cases
    test_cases = [
        ("sample_input.docx", "Original Sample"),
        ("test_input_variant1.docx", "Variant 1 - Description at End"),
        ("test_input_variant2.docx", "Variant 2 - Description in Middle"),
        ("test_input_variant3.docx", "Variant 3 - Multiple Tables"),
        ("test_input_variant4.docx", "Variant 4 - No Description Column"),
    ]
    
    results = []
    
    # Run each test
    for input_file, variant_name in test_cases:
        success = test_processor_variant(input_file, variant_name)
        results.append((variant_name, success))
    
    # Summary
    print(f"\n{'='*70}")
    print("📊 TEST SUMMARY")
    print(f"{'='*70}")
    
    passed = 0
    total = len(results)
    
    for variant_name, success in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{status}: {variant_name}")
        if success:
            passed += 1
    
    print(f"\n🎯 OVERALL RESULTS: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED! Processor is robust across different formats.")
    else:
        print("⚠️  Some tests failed. Check error messages above.")
    
    return passed == total


def test_individual_variant(variant_number: int):
    """Test a specific variant by number."""
    variants = {
        1: ("test_input_variant1.docx", "Variant 1 - Description at End"),
        2: ("test_input_variant2.docx", "Variant 2 - Description in Middle"),
        3: ("test_input_variant3.docx", "Variant 3 - Multiple Tables"),
        4: ("test_input_variant4.docx", "Variant 4 - No Description Column"),
    }
    
    if variant_number in variants:
        input_file, variant_name = variants[variant_number]
        test_processor_variant(input_file, variant_name)
    else:
        print(f"❌ Invalid variant number: {variant_number}")
        print("Available variants: 1, 2, 3, 4")


def main():
    """Main function with menu options."""
    import sys
    
    if len(sys.argv) > 1:
        try:
            variant_num = int(sys.argv[1])
            test_individual_variant(variant_num)
        except ValueError:
            if sys.argv[1] == "all":
                run_all_tests()
            else:
                print("Usage: python test_runner.py [all|1|2|3|4]")
    else:
        # Interactive menu
        print("🧪 Insurance Form Processor Test Runner")
        print("=" * 40)
        print("1. Test Variant 1 (Description at end)")
        print("2. Test Variant 2 (Description in middle)")
        print("3. Test Variant 3 (Multiple tables)")
        print("4. Test Variant 4 (No Description column)")
        print("5. Run ALL tests")
        print("0. Exit")
        
        while True:
            try:
                choice = input("\nEnter your choice (0-5): ").strip()
                
                if choice == "0":
                    print("Goodbye!")
                    break
                elif choice == "5":
                    run_all_tests()
                    break
                elif choice in ["1", "2", "3", "4"]:
                    test_individual_variant(int(choice))
                    break
                else:
                    print("Invalid choice. Please enter 0-5.")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")


if __name__ == "__main__":
    main()
