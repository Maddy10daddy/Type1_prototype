#!/usr/bin/env python3
"""
Setup verification script for Question Variation Generator.
Run this to ensure everything is configured correctly.
"""

import os
import sys


def check_item(description, check_func):
    """Check an item and print result."""
    print(f"  Checking {description}...", end=" ")
    try:
        result, message = check_func()
        if result:
            print(f"✅ {message}")
            return True
        else:
            print(f"❌ {message}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def check_env_file():
    """Check if .env file exists."""
    if os.path.exists(".env"):
        return True, "Found"
    else:
        return False, "Not found - please create from .env.example"


def check_api_key():
    """Check if API key is configured."""
    try:
        from dotenv import load_dotenv
        load_dotenv()
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            return False, "Not configured in .env file"
        elif api_key == "your_gemini_api_key_here":
            return False, "Still using placeholder value"
        elif len(api_key) < 20:
            return False, "Looks invalid (too short)"
        else:
            return True, f"Configured ({api_key[:8]}...)"
    except ImportError:
        return False, "python-dotenv not installed"


def check_dependencies():
    """Check if required packages are installed."""
    required = [
        "langchain",
        "langchain_google_genai",
        "langgraph",
        "google.generativeai"
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package.replace("-", "_"))
        except ImportError:
            missing.append(package)
    
    if missing:
        return False, f"Missing: {', '.join(missing)}"
    else:
        return True, "All installed"


def check_directories():
    """Check if required directories exist."""
    dirs = ["prompts", "input", "output"]
    missing = [d for d in dirs if not os.path.exists(d)]
    
    if missing:
        return False, f"Missing: {', '.join(missing)}"
    else:
        return True, "All present"


def check_prompts():
    """Check if prompt files exist."""
    prompts = [
        "prompts/plan_generation_prompt.txt",
        "prompts/variation_generation_prompt.txt",
        "prompts/scoring_prompt.txt"
    ]
    missing = [p for p in prompts if not os.path.exists(p)]
    
    if missing:
        return False, f"Missing: {len(missing)} file(s)"
    else:
        return True, "All 3 prompt files present"


def check_input_files():
    """Check if there are any input files."""
    if not os.path.exists("input"):
        return False, "Input directory missing"
    
    files = [f for f in os.listdir("input") if f.endswith(".md")]
    if not files:
        return False, "No .md files in input/"
    else:
        return True, f"Found {len(files)} file(s)"


def test_api_connection():
    """Test connection to Gemini API."""
    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
        from dotenv import load_dotenv
        
        load_dotenv()
        api_key = os.getenv("GOOGLE_API_KEY")
        
        if not api_key or api_key == "your_gemini_api_key_here":
            return False, "API key not properly configured"
        
        # Try to initialize the model
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=api_key,
            temperature=0.7
        )
        
        # Try a simple test
        response = llm.invoke("Say 'OK' if you can hear me.")
        
        if response and response.content:
            return True, "Connection successful"
        else:
            return False, "No response from API"
            
    except Exception as e:
        return False, f"Error: {str(e)[:50]}"


def main():
    """Main verification function."""
    print("\n" + "="*70)
    print(" 🔍 SETUP VERIFICATION")
    print("="*70 + "\n")
    
    checks = [
        ("Environment file (.env)", check_env_file),
        ("API key configuration", check_api_key),
        ("Python dependencies", check_dependencies),
        ("Required directories", check_directories),
        ("Prompt template files", check_prompts),
        ("Input markdown files", check_input_files),
    ]
    
    results = []
    for description, check_func in checks:
        results.append(check_item(description, check_func))
    
    print("\n" + "-"*70)
    
    # Optional API connection test
    print("\n  Optional: Test API connection? (y/N): ", end="")
    response = input().strip().lower()
    
    if response == 'y':
        print("\n  Testing API connection (this may take a moment)...", end=" ")
        api_result, api_message = test_api_connection()
        if api_result:
            print(f"✅ {api_message}")
            results.append(True)
        else:
            print(f"❌ {api_message}")
            results.append(False)
    
    # Summary
    print("\n" + "="*70)
    passed = sum(results)
    total = len(results)
    
    if all(results):
        print(f" ✅ ALL CHECKS PASSED ({passed}/{total})")
        print("="*70)
        print("\n 🚀 You're ready to run the generator!")
        print("\n    python run.py")
        print("    # or")
        print("    python question_variation_generator.py\n")
    else:
        print(f" ⚠️  SOME CHECKS FAILED ({passed}/{total} passed)")
        print("="*70)
        print("\n Please fix the issues above before running the generator.\n")
        
        # Provide helpful hints
        if not results[0]:  # .env file
            print(" 💡 Tip: Copy .env.example to .env")
            print("    cp .env.example .env\n")
        
        if not results[1]:  # API key
            print(" 💡 Tip: Get your API key from Google AI Studio")
            print("    https://makersuite.google.com/app/apikey\n")
        
        if not results[2]:  # Dependencies
            print(" 💡 Tip: Install dependencies with:")
            print("    pip install -r requirements.txt\n")
        
        if not results[5]:  # Input files
            print(" 💡 Tip: Create a markdown file in the input/ directory")
            print("    See input/sample_question.md for an example\n")
    
    print("="*70 + "\n")
    
    return all(results)


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
