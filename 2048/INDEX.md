# 📚 Documentation Index

Quick navigation guide for the Question Variation Generator project.

---

## 🚀 Start Here

### New to the Project?
1. **[SUMMARY.md](SUMMARY.md)** - Project overview and what was built
2. **[QUICKSTART.md](QUICKSTART.md)** - Get running in 5 minutes
3. **[README.md](README.md)** - Complete documentation

### Need Help?
- **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** - Common issues and solutions
- **[verify_setup.py](verify_setup.py)** - Run this to diagnose issues

---

## 📖 Documentation Guide

### 📋 Essential Reading

| Document | Purpose | When to Read |
|----------|---------|--------------|
| **[SUMMARY.md](SUMMARY.md)** | What was built, key features | First - get overview |
| **[QUICKSTART.md](QUICKSTART.md)** | 5-minute setup guide | First - before starting |
| **[README.md](README.md)** | Complete project documentation | After setup - learn details |

### 🔧 Technical Details

| Document | Purpose | When to Read |
|----------|---------|--------------|
| **[WORKFLOW.md](WORKFLOW.md)** | How the LangGraph works | When understanding workflow |
| **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** | File organization | When navigating project |
| **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** | Problem solving | When issues occur |

---

## 🗂️ File Reference

### Core System Files

```
question_variation_generator.py  Main LangGraph implementation
config.py                        Configuration settings
requirements.txt                 Python dependencies
```

### Runner Scripts

```
run.py              ⭐ Interactive runner (START HERE)
batch_process.py    Process multiple questions
verify_setup.py     Verify installation
sample.py           Usage examples
```

### Configuration

```
.env.example        Template for API key (copy to .env)
.gitignore          Git ignore rules
```

### Prompt Templates

```
prompts/
├── plan_generation_prompt.txt      Step 1: Plan creation
├── variation_generation_prompt.txt Step 2: Generate variation
└── scoring_prompt.txt              Step 3: Score quality
```

### Input/Output

```
input/
└── sample_question.md          Example question

output/
├── successful_variations/      Passed variations
└── failed_variations/          Failed variations
```

---

## 🎯 Quick Actions

### First Time Setup
```bash
pip install -r requirements.txt
cp .env.example .env
# Add your API key to .env
python verify_setup.py
```

### Generate Variation
```bash
python run.py
```

### Batch Processing
```bash
python batch_process.py
```

### Check Status
```bash
python verify_setup.py
```

---

## 📊 Documentation Map

```
INDEX.md (You are here)
│
├── Getting Started
│   ├── SUMMARY.md          ← What is this project?
│   ├── QUICKSTART.md       ← How do I start?
│   └── README.md           ← How do I use it?
│
├── Technical Details
│   ├── WORKFLOW.md         ← How does it work?
│   └── PROJECT_STRUCTURE.md ← What's in each file?
│
└── Help & Support
    └── TROUBLESHOOTING.md  ← Something's wrong?
```

---

## 🎓 Learning Path

### Beginner (0-15 minutes)
1. Read [SUMMARY.md](SUMMARY.md) - understand what it does
2. Follow [QUICKSTART.md](QUICKSTART.md) - get it running
3. Run `python run.py` - try it yourself

### Intermediate (15-45 minutes)
4. Read [README.md](README.md) - learn all features
5. Read [WORKFLOW.md](WORKFLOW.md) - understand the process
6. Try customizing `config.py` - adjust settings
7. Edit `prompts/*.txt` - customize behavior

### Advanced (45+ minutes)
8. Read [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) - full structure
9. Study `question_variation_generator.py` - understand code
10. Read [sample.py](sample.py) - programmatic usage
11. Modify the workflow - add custom nodes

---

## 🔍 Find Information By Topic

### Setup & Installation
- Initial setup: **[QUICKSTART.md](QUICKSTART.md)** → Step 1-2
- Verify setup: Run **[verify_setup.py](verify_setup.py)**
- API key issues: **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** → API Issues
- Dependencies: **[requirements.txt](requirements.txt)**

### Usage
- Basic usage: **[QUICKSTART.md](QUICKSTART.md)** → Step 4-5
- Interactive mode: Run **[run.py](run.py)**
- Batch processing: Run **[batch_process.py](batch_process.py)**
- Examples: **[sample.py](sample.py)**

### Customization
- Change threshold: **[config.py](config.py)** → `SCORE_THRESHOLD`
- Change model: **[config.py](config.py)** → `MODEL_NAME`
- Adjust prompts: **[prompts/](prompts/)** directory
- Modify workflow: **[question_variation_generator.py](question_variation_generator.py)**

### Understanding
- How it works: **[WORKFLOW.md](WORKFLOW.md)**
- File organization: **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)**
- What was built: **[SUMMARY.md](SUMMARY.md)**
- Complete guide: **[README.md](README.md)**

### Troubleshooting
- Common issues: **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)**
- Setup check: **[verify_setup.py](verify_setup.py)**
- Error patterns: **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** → Error Patterns

---

## 📝 Cheat Sheet

### Most Common Commands
```bash
# Setup
pip install -r requirements.txt && cp .env.example .env

# Verify
python verify_setup.py

# Run (interactive)
python run.py

# Run (batch)
python batch_process.py

# Check output
ls -la output/successful_variations/
```

### Most Common Customizations
```python
# config.py
SCORE_THRESHOLD = 6.5    # Lower threshold
MAX_RETRIES = 5          # More attempts
MODEL_NAME = "gemini-1.5-pro"  # Better model
```

### Most Common Issues
1. **API key not set** → Copy `.env.example` to `.env` and add key
2. **Dependencies missing** → Run `pip install -r requirements.txt`
3. **Low scores** → Lower `SCORE_THRESHOLD` or adjust prompts
4. **Model not found** → Change `MODEL_NAME` to `"gemini-1.5-flash"`

---

## 📞 Quick Reference

| I want to... | Go to... |
|--------------|----------|
| Understand what this is | [SUMMARY.md](SUMMARY.md) |
| Get started quickly | [QUICKSTART.md](QUICKSTART.md) |
| Learn everything | [README.md](README.md) |
| Understand the workflow | [WORKFLOW.md](WORKFLOW.md) |
| Find a specific file | [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) |
| Fix a problem | [TROUBLESHOOTING.md](TROUBLESHOOTING.md) |
| Run it now | `python run.py` |
| Check my setup | `python verify_setup.py` |
| See examples | [sample.py](sample.py) |
| Customize prompts | [prompts/](prompts/) directory |
| Change settings | [config.py](config.py) |

---

## 🎯 Common Workflows

### Workflow 1: First Time User
```
SUMMARY.md → QUICKSTART.md → verify_setup.py → run.py → README.md
```

### Workflow 2: Quick Setup
```
QUICKSTART.md (Steps 1-3) → run.py
```

### Workflow 3: Troubleshooting
```
verify_setup.py → TROUBLESHOOTING.md → Fix issue → run.py
```

### Workflow 4: Customization
```
README.md → config.py (edit) → prompts/ (edit) → run.py (test)
```

### Workflow 5: Deep Understanding
```
SUMMARY.md → WORKFLOW.md → PROJECT_STRUCTURE.md → Source code
```

---

## 📚 All Documentation Files

1. **INDEX.md** ← You are here (Navigation guide)
2. **SUMMARY.md** - Project summary and features
3. **QUICKSTART.md** - 5-minute setup guide
4. **README.md** - Complete documentation
5. **WORKFLOW.md** - Technical workflow details
6. **PROJECT_STRUCTURE.md** - File organization
7. **TROUBLESHOOTING.md** - Common issues

**Total: 7 documentation files + Code comments**

---

## 🌟 Recommended Reading Order

### For Users (Want to use it)
1. SUMMARY.md (2 min)
2. QUICKSTART.md (5 min)
3. Run it! (2 min)
4. README.md (10 min)

### For Developers (Want to understand it)
1. SUMMARY.md (2 min)
2. WORKFLOW.md (10 min)
3. PROJECT_STRUCTURE.md (10 min)
4. Source code (30 min)

### For Troubleshooters (Something's wrong)
1. verify_setup.py (1 min)
2. TROUBLESHOOTING.md (5 min)
3. Fix and retry (varies)

---

**Last Updated**: November 2024  
**Project Version**: 1.0  
**Status**: Production Ready ✅

---

💡 **Tip**: Bookmark this page for quick navigation!
