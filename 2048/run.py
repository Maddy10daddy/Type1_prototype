#!/usr/bin/env python3
"""
Simple runner script for the Question Variation Generator.
"""

import sys
import os
from question_variation_generator import QuestionVariationGenerator
import config


def print_banner():
    """Print a nice banner."""
    print("\n" + "="*70)
    print(" 📚 QUESTION VARIATION GENERATOR")
    print("="*70 + "\n")


def check_setup():
    """Check if the setup is complete."""
    issues = []
    
    # Check API key
    if not config.GOOGLE_API_KEY or config.GOOGLE_API_KEY == "your_gemini_api_key_here":
        issues.append("❌ Google API key not configured")
        issues.append("   → Create a .env file and add your GOOGLE_API_KEY")
    
    # Check if prompts directory exists
    if not os.path.exists(config.PROMPTS_DIR):
        issues.append("❌ Prompts directory not found")
    
    # Check if input directory exists
    if not os.path.exists(config.INPUT_DIR):
        issues.append("❌ Input directory not found")
        os.makedirs(config.INPUT_DIR, exist_ok=True)
        issues.append("   ✓ Created input directory")
    
    return issues


def list_input_files():
    """List available input files."""
    if not os.path.exists(config.INPUT_DIR):
        return []
    
    files = [f for f in os.listdir(config.INPUT_DIR) if f.endswith('.md')]
    return files


def main():
    """Main runner function."""
    print_banner()
    
    # Check setup
    print("🔍 Checking setup...")
    issues = check_setup()
    
    if issues:
        print("\n⚠️  Setup Issues Found:\n")
        for issue in issues:
            print(f"  {issue}")
        print("\nPlease resolve these issues before running.\n")
        sys.exit(1)
    
    print("✅ Setup looks good!\n")
    
    # List available input files
    input_files = list_input_files()
    
    if not input_files:
        print("❌ No input markdown files found in the input/ directory.")
        print("\nPlease create a markdown file with your question in the input/ directory.")
        print("Example: input/my_question.md\n")
        sys.exit(1)
    
    print(f"📂 Found {len(input_files)} input file(s):\n")
    for i, file in enumerate(input_files, 1):
        print(f"  {i}. {file}")
    
    # Get user choice
    if len(input_files) == 1:
        choice = 0
        print(f"\n→ Processing: {input_files[0]}")
    else:
        print("\n")
        try:
            choice = int(input("Select a file number (or press Enter for first): ") or "1") - 1
            if choice < 0 or choice >= len(input_files):
                print("❌ Invalid choice")
                sys.exit(1)
        except ValueError:
            print("❌ Invalid input")
            sys.exit(1)
    
    input_file = os.path.join(config.INPUT_DIR, input_files[choice])
    
    # Initialize generator
    print("\n🔧 Initializing generator...")
    try:
        generator = QuestionVariationGenerator()
    except Exception as e:
        print(f"\n❌ Error initializing generator: {e}")
        sys.exit(1)
    
    # Generate variation
    try:
        result = generator.generate_variation(input_file)
        
        # Print summary
        print("\n" + "="*70)
        print(" 📊 GENERATION SUMMARY")
        print("="*70)
        print(f"\n  Status:     {result['status']}")
        print(f"  Iterations: {result['iteration']}")
        print(f"  Score:      {result['score_result'].get('overall_score', 0)}/10")
        print(f"  Threshold:  {config.SCORE_THRESHOLD}/10")
        
        if result['status'] == 'SUCCESS':
            print(f"\n  ✅ Variation saved to: {config.SUCCESSFUL_VARIATIONS_DIR}/")
        else:
            print(f"\n  ⚠️  Variation saved to: {config.FAILED_VARIATIONS_DIR}/")
            print("     (Review and adjust prompts if needed)")
        
        print("\n" + "="*70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error during generation: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
