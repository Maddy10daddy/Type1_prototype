#!/usr/bin/env python3
"""
Batch processor for generating variations of multiple questions.
"""

import os
import sys
import time
from datetime import datetime
from question_variation_generator import QuestionVariationGenerator
import config


def print_header():
    """Print batch processing header."""
    print("\n" + "="*70)
    print(" 📦 BATCH QUESTION VARIATION GENERATOR")
    print("="*70 + "\n")


def get_input_files():
    """Get all markdown files from input directory."""
    if not os.path.exists(config.INPUT_DIR):
        return []
    
    files = [f for f in os.listdir(config.INPUT_DIR) 
             if f.endswith('.md')]
    return sorted(files)


def format_duration(seconds):
    """Format duration in human-readable format."""
    if seconds < 60:
        return f"{seconds:.1f}s"
    elif seconds < 3600:
        minutes = seconds / 60
        return f"{minutes:.1f}m"
    else:
        hours = seconds / 3600
        return f"{hours:.1f}h"


def main():
    """Main batch processing function."""
    print_header()
    
    # Get input files
    input_files = get_input_files()
    
    if not input_files:
        print("❌ No markdown files found in input/ directory.\n")
        sys.exit(1)
    
    print(f"📂 Found {len(input_files)} question(s) to process:\n")
    for i, file in enumerate(input_files, 1):
        print(f"  {i}. {file}")
    
    # Confirm processing
    print(f"\n⚠️  This will process all {len(input_files)} question(s).")
    print(f"   Estimated time: ~{len(input_files) * 2}-{len(input_files) * 5} minutes")
    print(f"   API calls: ~{len(input_files) * 3}-{len(input_files) * 9} calls\n")
    
    response = input("Continue? (y/N): ").strip().lower()
    if response != 'y':
        print("\n❌ Batch processing cancelled.\n")
        sys.exit(0)
    
    # Initialize generator
    print("\n🔧 Initializing generator...")
    try:
        generator = QuestionVariationGenerator()
    except Exception as e:
        print(f"\n❌ Error initializing generator: {e}\n")
        sys.exit(1)
    
    print("✅ Generator ready!\n")
    
    # Process each file
    results = []
    start_time = time.time()
    
    for i, filename in enumerate(input_files, 1):
        filepath = os.path.join(config.INPUT_DIR, filename)
        
        print("="*70)
        print(f" 📝 Processing {i}/{len(input_files)}: {filename}")
        print("="*70)
        
        try:
            file_start = time.time()
            result = generator.generate_variation(filepath)
            file_duration = time.time() - file_start
            
            results.append({
                'filename': filename,
                'status': result['status'],
                'score': result['score_result'].get('overall_score', 0),
                'iterations': result['iteration'],
                'duration': file_duration,
                'success': result['status'] == 'SUCCESS'
            })
            
            print(f"\n✓ Completed in {format_duration(file_duration)}")
            
        except Exception as e:
            print(f"\n❌ Error processing {filename}: {e}")
            results.append({
                'filename': filename,
                'status': 'ERROR',
                'score': 0,
                'iterations': 0,
                'duration': 0,
                'success': False,
                'error': str(e)
            })
        
        # Small delay between requests to avoid rate limiting
        if i < len(input_files):
            print("\n⏳ Waiting 2 seconds before next question...")
            time.sleep(2)
    
    total_duration = time.time() - start_time
    
    # Print summary
    print("\n" + "="*70)
    print(" 📊 BATCH PROCESSING SUMMARY")
    print("="*70 + "\n")
    
    successful = sum(1 for r in results if r['success'])
    failed = len(results) - successful
    
    print(f"  Total Processed:  {len(results)}")
    print(f"  ✅ Successful:     {successful}")
    print(f"  ❌ Failed:         {failed}")
    print(f"  ⏱️  Total Time:     {format_duration(total_duration)}")
    print(f"  ⚡ Avg Time/Q:     {format_duration(total_duration/len(results))}")
    
    # Detailed results
    print("\n" + "-"*70)
    print(" 📋 DETAILED RESULTS")
    print("-"*70 + "\n")
    
    for i, result in enumerate(results, 1):
        status_icon = "✅" if result['success'] else "❌"
        print(f"  {i}. {status_icon} {result['filename']}")
        print(f"     Status: {result['status']} | "
              f"Score: {result['score']:.1f}/10 | "
              f"Iterations: {result['iterations']} | "
              f"Time: {format_duration(result['duration'])}")
        
        if 'error' in result:
            print(f"     Error: {result['error']}")
        print()
    
    # Statistics
    if successful > 0:
        avg_score = sum(r['score'] for r in results if r['success']) / successful
        avg_iterations = sum(r['iterations'] for r in results if r['success']) / successful
        
        print("-"*70)
        print(" 📈 STATISTICS (Successful Only)")
        print("-"*70)
        print(f"  Average Score:      {avg_score:.2f}/10")
        print(f"  Average Iterations: {avg_iterations:.1f}")
        print(f"  Success Rate:       {(successful/len(results)*100):.1f}%")
    
    print("\n" + "="*70)
    
    # Save summary report
    report_file = os.path.join(
        config.OUTPUT_DIR,
        f"batch_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    )
    
    with open(report_file, 'w') as f:
        f.write("BATCH PROCESSING REPORT\n")
        f.write("="*70 + "\n\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total Processed: {len(results)}\n")
        f.write(f"Successful: {successful}\n")
        f.write(f"Failed: {failed}\n")
        f.write(f"Total Duration: {format_duration(total_duration)}\n\n")
        
        f.write("DETAILED RESULTS\n")
        f.write("-"*70 + "\n\n")
        
        for i, result in enumerate(results, 1):
            f.write(f"{i}. {result['filename']}\n")
            f.write(f"   Status: {result['status']}\n")
            f.write(f"   Score: {result['score']:.1f}/10\n")
            f.write(f"   Iterations: {result['iterations']}\n")
            f.write(f"   Duration: {format_duration(result['duration'])}\n")
            if 'error' in result:
                f.write(f"   Error: {result['error']}\n")
            f.write("\n")
    
    print(f"\n📄 Summary report saved to: {report_file}")
    print("\n🎉 Batch processing complete!\n")


if __name__ == "__main__":
    main()
