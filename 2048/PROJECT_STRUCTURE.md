# Project Structure

Complete overview of the Question Variation Generator project.

## 📁 Directory Tree

```
question-variation-generator/
│
├── 📄 Core Files
│   ├── question_variation_generator.py  # Main LangGraph implementation
│   ├── config.py                        # Configuration settings
│   └── requirements.txt                 # Python dependencies
│
├── 🚀 Runner Scripts
│   ├── run.py                          # Interactive runner (RECOMMENDED)
│   ├── batch_process.py                # Batch processing utility
│   ├── verify_setup.py                 # Setup verification tool
│   └── sample.py                       # Usage examples
│
├── 📝 Documentation
│   ├── README.md                       # Main documentation
│   ├── QUICKSTART.md                   # Quick start guide
│   ├── WORKFLOW.md                     # Workflow explanation
│   └── PROJECT_STRUCTURE.md            # This file
│
├── 🎯 Prompt Templates
│   └── prompts/
│       ├── plan_generation_prompt.txt      # System prompt for planning
│       ├── variation_generation_prompt.txt # System prompt for variation
│       └── scoring_prompt.txt             # System prompt for scoring
│
├── 📥 Input
│   └── input/
│       └── sample_question.md          # Example question
│
├── 📤 Output
│   └── output/
│       ├── successful_variations/       # Passed variations
│       ├── failed_variations/          # Failed variations (for review)
│       └── batch_report_*.txt          # Batch processing reports
│
├── ⚙️ Configuration
│   ├── .env                            # Environment variables (YOU CREATE THIS)
│   ├── .env.example                    # Template for .env
│   └── .gitignore                      # Git ignore rules
│
└── 📊 Generated Files (runtime)
    └── output/
        ├── successful_variations/variation_TIMESTAMP.md
        └── failed_variations/variation_TIMESTAMP.md
```

## 📦 File Descriptions

### Core Implementation

#### `question_variation_generator.py`
**Main application file with LangGraph workflow**

- **Class**: `QuestionVariationGenerator`
- **Key Methods**:
  - `generate_plan_node()` - Creates variation plan
  - `modify_wording_node()` - Generates variation
  - `score_variation_node()` - Evaluates variation
  - `decide_next_step()` - Routing logic
  - `save_output_node()` - Saves results
- **Graph Structure**: StateGraph with conditional edges
- **State Management**: TypedDict with all workflow state
- **Dependencies**: LangChain, LangGraph, Google Gemini

#### `config.py`
**Centralized configuration**

- API key management
- Model settings (default: gemini-2.0-flash-exp)
- Threshold configuration (default: 7.0/10)
- Max retries (default: 3)
- Directory paths
- Environment variable loading

### Runner Scripts

#### `run.py` ⭐ RECOMMENDED
**Interactive runner with user-friendly interface**

- Lists available input files
- Provides selection menu
- Shows real-time progress
- Displays comprehensive summary
- Best for: Single question processing

#### `batch_process.py`
**Batch processing for multiple questions**

- Processes all input files automatically
- Shows progress for each question
- Generates summary report
- Estimates time and API usage
- Rate limiting between requests
- Best for: Processing multiple questions

#### `verify_setup.py`
**Setup verification tool**

- Checks .env file existence
- Validates API key configuration
- Verifies dependencies installed
- Checks directory structure
- Validates prompt files
- Optional API connection test
- Best for: Initial setup and troubleshooting

#### `sample.py`
**Programmatic usage examples**

- Example 1: Basic single question
- Example 2: Custom configuration
- Example 3: Accessing detailed results
- Example 4: Error handling patterns
- Best for: Learning API integration

### Documentation

#### `README.md`
**Main project documentation**
- Features overview
- Setup instructions
- Usage guide
- Configuration options
- Scoring criteria explanation
- Troubleshooting

#### `QUICKSTART.md`
**5-minute setup guide**
- Step-by-step setup
- Quick verification
- First run instructions
- Common customizations
- Example workflow

#### `WORKFLOW.md`
**Technical workflow documentation**
- Graph structure diagram
- Node descriptions
- State management
- Feedback loop explanation
- Scoring criteria breakdown
- Extension possibilities

#### `PROJECT_STRUCTURE.md`
**This file - complete structure overview**

### Prompt Templates

#### `prompts/plan_generation_prompt.txt`
**System prompt for plan generation (LLM Call #1)**

- Role: Educational content strategist
- Task: Analyze question and create variation plan
- Considerations: Context, wording, structure, data, terminology
- Output: Structured plan with strategy and changes

#### `prompts/variation_generation_prompt.txt`
**System prompt for variation generation (LLM Call #2)**

- Role: Expert question writer
- Task: Create variation following the plan
- Guidelines: Copyright safety, natural phrasing, clarity
- Output: Clean markdown question variation

#### `prompts/scoring_prompt.txt`
**System prompt for scoring (LLM Call #3)**

- Role: Expert evaluator
- Task: Evaluate variation quality
- Criteria: 4 weighted categories (Copyright 30%, Concept 30%, Quality 20%, Structure 20%)
- Output: JSON with scores and feedback

### Input/Output

#### `input/`
**User-provided questions in markdown format**

Structure:
```markdown
# Question Title
## Question
[Question text]
## Options (optional)
## Answer (optional)
```

#### `output/successful_variations/`
**Variations that passed threshold**

Each file contains:
- Status and metadata
- Original question
- Generated variation
- Complete scoring details
- Plan used
- Iteration count

#### `output/failed_variations/`
**Variations that didn't pass after max retries**

Same structure as successful, useful for:
- Understanding failure patterns
- Adjusting prompts
- Reviewing near-misses
- Lowering threshold if too strict

### Configuration Files

#### `.env` (YOU CREATE THIS)
**Environment variables - NOT in version control**

Required content:
```bash
GOOGLE_API_KEY=your_actual_api_key_here
```

#### `.env.example`
**Template for .env file**

Shows required format without actual key

#### `.gitignore`
**Git ignore rules**

Excludes:
- `.env` file (security)
- Python cache files
- Virtual environments
- IDE files
- OS files

## 🔄 Data Flow

```
1. User creates question → input/question.md

2. Runner script loads question → question_variation_generator.py

3. LangGraph workflow:
   a. Generate Plan (LLM #1) → plan
   b. Modify Wording (LLM #2) → variation
   c. Score Variation (LLM #3) → score_result
   d. Decision:
      - If score ≥ threshold → save to successful_variations/
      - If iteration < max_retries → loop back to (a) with feedback
      - If iteration = max_retries → save to failed_variations/

4. Output saved:
   - variation_TIMESTAMP.md in appropriate folder
   - Batch report (if batch processing)
```

## 📊 State Management

The `GraphState` TypedDict maintains workflow state:

```python
{
    "original_question": str,     # Input from markdown
    "plan": str,                   # Generated plan
    "variation": str,              # Generated variation
    "score_result": dict,          # Scoring JSON
    "iteration": int,              # Current attempt
    "status": str,                 # SUCCESS/FAILED
    "messages": list               # LangChain messages
}
```

## 🎯 Entry Points

| Script | Command | Use Case |
|--------|---------|----------|
| Interactive | `python run.py` | Single question, user-friendly |
| Batch | `python batch_process.py` | Multiple questions, automated |
| Direct | `python question_variation_generator.py` | Default sample, quick test |
| Verify | `python verify_setup.py` | Setup check, troubleshooting |
| Examples | `python sample.py` | Learning, integration examples |

## 🔧 Customization Points

1. **Scoring Threshold**: `config.py` → `SCORE_THRESHOLD`
2. **Max Retries**: `config.py` → `MAX_RETRIES`
3. **Model**: `config.py` → `MODEL_NAME`
4. **Prompts**: `prompts/*.txt` → Edit prompt templates
5. **Scoring Criteria**: `prompts/scoring_prompt.txt` → Adjust weights

## 📈 Typical Workflow

### First Time Setup
```bash
1. pip install -r requirements.txt
2. cp .env.example .env
3. # Add API key to .env
4. python verify_setup.py
```

### Single Question
```bash
1. Create input/my_question.md
2. python run.py
3. Check output/successful_variations/
```

### Batch Processing
```bash
1. Create multiple input/*.md files
2. python batch_process.py
3. Review batch report
```

### Customization
```bash
1. Edit config.py (thresholds, retries)
2. Edit prompts/*.txt (behavior)
3. Test with python run.py
```

## 🎓 Learning Path

1. **Read**: `QUICKSTART.md` - Get started quickly
2. **Run**: `python verify_setup.py` - Check setup
3. **Try**: `python run.py` - Process sample question
4. **Understand**: `WORKFLOW.md` - Learn the workflow
5. **Customize**: Edit `prompts/*.txt` - Adjust behavior
6. **Integrate**: Study `sample.py` - Use programmatically
7. **Scale**: Use `batch_process.py` - Process multiple

## 📝 Notes

- All markdown files use standard Markdown syntax
- Output files include timestamps for uniqueness
- Failed variations are saved for analysis
- Prompt templates are plain text for easy editing
- Configuration is centralized in `config.py`
- State is immutable (new dict returned each node)
- Graph is compiled once, reused for all questions

## 🔐 Security

- `.env` is gitignored (never committed)
- API key loaded from environment only
- No hardcoded credentials
- Output files contain no API keys
- Prompts are non-executable text

## 🚀 Extension Ideas

- Add human-in-the-loop approval node
- Implement consensus scoring (multiple LLMs)
- Create web UI (Streamlit/Gradio)
- Add question type detection
- Generate solution variations
- Export to various formats (JSON, CSV, PDF)
- Integration with LMS platforms
- Automated quality reporting
- Cost tracking and optimization
