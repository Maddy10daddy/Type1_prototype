#!/usr/bin/env python3
"""
Example script showing how to use the Question Variation Generator programmatically.
"""

from question_variation_generator import QuestionVariationGenerator
import config


def example_single_question():
    """Example: Generate variation for a single question."""
    print("Example 1: Single Question Processing\n")
    
    # Initialize the generator
    generator = QuestionVariationGenerator()
    
    # Process a question
    result = generator.generate_variation("input/sample_question.md")
    
    # Access results
    print(f"Status: {result['status']}")
    print(f"Score: {result['score_result'].get('overall_score', 0)}/10")
    print(f"Iterations: {result['iteration']}")
    
    return result


def example_with_custom_config():
    """Example: Using custom configuration."""
    print("\nExample 2: Custom Configuration\n")
    
    # Temporarily modify config
    original_threshold = config.SCORE_THRESHOLD
    config.SCORE_THRESHOLD = 6.5  # Lower threshold
    
    generator = QuestionVariationGenerator()
    
    # Process question
    result = generator.generate_variation("input/sample_question.md")
    
    # Restore original config
    config.SCORE_THRESHOLD = original_threshold
    
    print(f"Used custom threshold: 6.5/10")
    print(f"Result: {result['status']}")
    
    return result


def example_access_details():
    """Example: Accessing detailed scoring information."""
    print("\nExample 3: Accessing Detailed Information\n")
    
    generator = QuestionVariationGenerator()
    result = generator.generate_variation("input/sample_question.md")
    
    # Access detailed scoring
    score_result = result['score_result']
    
    print("Scoring Breakdown:")
    print(f"  Copyright Safety: {score_result.get('copyright_safety', {}).get('score', 0)}/10")
    print(f"  Concept Preservation: {score_result.get('concept_preservation', {}).get('score', 0)}/10")
    print(f"  Quality & Clarity: {score_result.get('quality_clarity', {}).get('score', 0)}/10")
    print(f"  Structural Integrity: {score_result.get('structural_integrity', {}).get('score', 0)}/10")
    
    # Access the generated variation
    print(f"\nGenerated Variation Preview:")
    print(result['variation'][:200] + "...")
    
    return result


def example_error_handling():
    """Example: Proper error handling."""
    print("\nExample 4: Error Handling\n")
    
    try:
        generator = QuestionVariationGenerator()
        
        # Try to process non-existent file
        result = generator.generate_variation("input/nonexistent.md")
        
    except FileNotFoundError as e:
        print(f"Caught error: File not found - {e}")
    except ValueError as e:
        print(f"Caught error: Invalid value - {e}")
    except Exception as e:
        print(f"Caught error: {type(e).__name__} - {e}")


def main():
    """Run all examples."""
    print("="*70)
    print(" 📚 QUESTION VARIATION GENERATOR - USAGE EXAMPLES")
    print("="*70 + "\n")
    
    print("These examples demonstrate programmatic usage of the generator.\n")
    
    # Check if API key is configured
    if not config.GOOGLE_API_KEY or config.GOOGLE_API_KEY == "your_gemini_api_key_here":
        print("❌ Error: API key not configured.")
        print("Please set GOOGLE_API_KEY in .env file before running examples.\n")
        return
    
    # Run examples (uncomment to execute)
    
    # Example 1: Basic usage
    # example_single_question()
    
    # Example 2: Custom configuration
    # example_with_custom_config()
    
    # Example 3: Detailed information access
    # example_access_details()
    
    # Example 4: Error handling
    # example_error_handling()
    
    print("\n💡 Tip: Uncomment the examples above to run them.")
    print("   Or use them as templates for your own scripts.\n")
    
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
