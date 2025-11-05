# Question Variation Generator

A sophisticated Type 1 question variation generator using LangChain, LangGraph, and Google Gemini API. This tool creates copyright-safe variations of educational questions while preserving their core concepts and difficulty levels.

## 🌟 Features

- **Intelligent Plan Generation**: Creates detailed strategies for question variation
- **Wording Modification**: Generates variations with completely different wording
- **Automated Scoring**: Multi-criteria evaluation system with feedback loop
- **Retry Mechanism**: Automatically improves variations based on scoring feedback
- **Clean Architecture**: Modular design with separate prompt templates

## 📋 Workflow

```
Input (Markdown) → Generate Plan → Modify Wording → Score Variation
                        ↑                                    ↓
                        └────────────── (if score < threshold)
                                             ↓
                                    (if score ≥ threshold)
                                             ↓
                                    Output (Success/Failed)
```

## 🏗️ Project Structure

```
.
├── config.py                          # Configuration settings
├── question_variation_generator.py    # Main LangGraph implementation
├── requirements.txt                   # Python dependencies
├── .env.example                       # Example environment variables
├── prompts/
│   ├── plan_generation_prompt.txt     # Prompt for plan generation
│   ├── variation_generation_prompt.txt # Prompt for variation creation
│   └── scoring_prompt.txt             # Prompt for scoring variations
├── input/
│   └── sample_question.md             # Sample input question
└── output/
    ├── successful_variations/         # Passed variations
    └── failed_variations/             # Failed variations (for review)
```

## 🚀 Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Key

Create a `.env` file from the example:

```bash
cp .env.example .env
```

Edit `.env` and add your Google Gemini API key:

```
GOOGLE_API_KEY=your_actual_api_key_here
```

**To get a Gemini API key:**
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy and paste it into the `.env` file

### 3. Prepare Input Question

Create or modify a markdown file in the `input/` directory with your question:

```markdown
# Question Title

## Question
[Your question text here]

## Options (if applicable)
- Option A: ...
- Option B: ...

## Answer (optional)
[Answer details]
```

## 💻 Usage

### Basic Usage

Run the generator on the sample question:

```bash
python question_variation_generator.py
```

### Custom Question

1. Create your question file in `input/` directory
2. Modify the `main()` function in `question_variation_generator.py` to point to your file, or:

```python
from question_variation_generator import QuestionVariationGenerator

generator = QuestionVariationGenerator()
result = generator.generate_variation("input/your_question.md")
```

## ⚙️ Configuration

Edit `config.py` to customize:

- **MODEL_NAME**: Default is `"gemini-2.0-flash-exp"`
- **SCORE_THRESHOLD**: Minimum score (0-10) to pass (default: 7.0)
- **MAX_RETRIES**: Maximum retry attempts (default: 3)

## 📊 Scoring Criteria

Variations are evaluated on:

1. **Copyright Safety (30%)**
   - No distinctive phrases copied
   - Sufficient linguistic distance
   - Independent expression

2. **Concept Preservation (30%)**
   - Same core concept tested
   - Equivalent difficulty level
   - Same learning objectives

3. **Quality & Clarity (20%)**
   - Clear and unambiguous wording
   - Professional tone
   - Grammatical correctness

4. **Structural Integrity (20%)**
   - Appropriate question structure
   - Logical flow
   - Complete and answerable

## 📁 Output Files

Each generated variation is saved with:
- Timestamp
- Original question
- Generated variation
- Complete scoring details
- Plan used
- Number of iterations

**Successful variations** → `output/successful_variations/`
**Failed variations** → `output/failed_variations/` (for manual review)

## 🔧 Customizing Prompts

You can customize the AI behavior by editing the prompt files in `prompts/`:

- **plan_generation_prompt.txt**: Controls how plans are created
- **variation_generation_prompt.txt**: Controls how variations are written
- **scoring_prompt.txt**: Controls evaluation criteria and scoring

## 🔄 Retry Mechanism

If a variation doesn't meet the threshold:
1. The scoring feedback is passed back to the planner
2. A new, improved plan is generated
3. A new variation is created
4. Process repeats up to `MAX_RETRIES` times

## 📝 Example Output

```
🚀 Starting Question Variation Generation
📖 Loaded question from: input/sample_question.md

🎯 Generating plan...
✓ Plan generated (Iteration 1)

✍️  Generating variation...
✓ Variation generated

📊 Scoring variation...
✓ Score: 8.5/10 ✅ PASS

💾 Saving output...
✅ Variation passed! Saving to successful_variations/
✓ Saved to: output/successful_variations/variation_20250104_174530.md

✨ Generation Complete - Status: SUCCESS
```

## 🐛 Troubleshooting

**API Key Error**: Ensure your `.env` file exists and contains a valid `GOOGLE_API_KEY`

**Module Not Found**: Install dependencies with `pip install -r requirements.txt`

**Low Scores**: Adjust the prompts in `prompts/` directory or lower `SCORE_THRESHOLD` in `config.py`

**Model Not Found**: The Gemini 2.0 Flash model might not be available yet. Update `MODEL_NAME` in `config.py` to `"gemini-1.5-flash"` or `"gemini-1.5-pro"`

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to submit issues or pull requests to improve the generator!
