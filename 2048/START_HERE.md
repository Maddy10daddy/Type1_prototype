# 🚀 START HERE

Welcome to the **Question Variation Generator**!

This is a complete Type 1 question variation system using LangGraph, LangChain, and Google Gemini API.

---

## ✨ What This Does

Creates **copyright-safe variations** of educational questions while:
- ✅ Preserving the core concept
- ✅ Maintaining difficulty level
- ✅ Using completely different wording
- ✅ Automatic quality scoring with feedback loop

---

## 🎯 Quick Start (5 minutes)

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Add Your API Key
```bash
# Copy the example file
cp .env.example .env

# Edit .env and paste your Gemini API key
# Get one free at: https://makersuite.google.com/app/apikey
```

Your `.env` should look like:
```
GOOGLE_API_KEY=AIzaSyD-your-actual-key-here
```

### 3️⃣ Verify Setup
```bash
python verify_setup.py
```

### 4️⃣ Run It!
```bash
python run.py
```

---

## 📖 Documentation Quick Links

### 🎓 Learning
- **New here?** → [GETTING_STARTED.md](GETTING_STARTED.md)
- **Want overview?** → [SUMMARY.md](SUMMARY.md)
- **Need details?** → [README.md](README.md)

### 🔧 Technical
- **How it works?** → [WORKFLOW.md](WORKFLOW.md)
- **File structure?** → [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
- **All docs?** → [INDEX.md](INDEX.md)

### 🆘 Help
- **Having issues?** → [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- **Setup problems?** → Run `python verify_setup.py`

---

## 🎬 What You Can Do

### Single Question
```bash
python run.py
```
Interactive mode - select and process one question.

### Multiple Questions
```bash
python batch_process.py
```
Process all questions in the `input/` folder automatically.

### Verify Setup
```bash
python verify_setup.py
```
Check that everything is configured correctly.

---

## 📁 Project Structure

```
├── 🚀 Run This
│   ├── run.py              ⭐ Start here!
│   ├── batch_process.py    Process multiple
│   └── verify_setup.py     Check setup
│
├── 📚 Read This
│   ├── START_HERE.md       ⭐ You are here
│   ├── GETTING_STARTED.md  Quick guide
│   ├── README.md           Full docs
│   └── INDEX.md            All docs
│
├── ⚙️ Configure This
│   ├── .env                API key (you create)
│   └── config.py           Settings
│
├── 📝 Edit This
│   └── prompts/            Customize AI behavior
│
└── 📥 Put Questions Here
    └── input/              Your markdown files
```

---

## 🎯 Example Usage

1. **Create a question** in `input/my_question.md`:
```markdown
# Sample Question

## Question
A company has 100 employees...

## Answer
Option A
```

2. **Run the generator**:
```bash
python run.py
```

3. **Check results**:
```bash
ls output/successful_variations/
```

---

## 🔑 Key Features

✅ **LangGraph Workflow** - Multi-step processing with feedback loop  
✅ **3 LLM Calls** - Plan → Generate → Score  
✅ **Auto Retry** - Improves based on feedback (max 3 attempts)  
✅ **Quality Scoring** - 4 criteria with 7.0/10 threshold  
✅ **Easy Customization** - Edit prompts and config  
✅ **Batch Processing** - Handle multiple questions  
✅ **Complete Docs** - 8 documentation files  

---

## ⚙️ Customize

### Change scoring threshold
Edit `config.py`:
```python
SCORE_THRESHOLD = 6.5  # Lower if too strict
```

### Change AI model
Edit `config.py`:
```python
MODEL_NAME = "gemini-1.5-pro"  # Better quality
```

### Change AI behavior
Edit files in `prompts/` directory.

---

## 📊 How It Works

```
┌─────────────┐
│ Your        │
│ Question    │
└──────┬──────┘
       │
       ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ Generate    │ ──→ │ Modify      │ ──→ │ Score       │
│ Plan        │     │ Wording     │     │ Variation   │
└─────────────┘     └─────────────┘     └──────┬──────┘
       ▲                                         │
       │                                         │
       └────────── (if score < 7.0) ────────────┘
                                                 │
                                                 ▼
                                        ┌─────────────┐
                                        │ Save Output │
                                        └─────────────┘
```

---

## 🎓 Learning Path

### Beginner (0-15 min)
1. This file (START_HERE.md)
2. Run `python verify_setup.py`
3. Run `python run.py`

### Intermediate (15-30 min)
4. Read [GETTING_STARTED.md](GETTING_STARTED.md)
5. Read [README.md](README.md)
6. Try customizing `config.py`

### Advanced (30+ min)
7. Read [WORKFLOW.md](WORKFLOW.md)
8. Study `question_variation_generator.py`
9. Customize prompts in `prompts/`

---

## 🆘 Common Issues

| Problem | Solution |
|---------|----------|
| "API key not found" | Create `.env` file with your key |
| "Module not found" | Run `pip install -r requirements.txt` |
| "Low scores" | Lower `SCORE_THRESHOLD` in config.py |
| "Model not found" | Change to `gemini-1.5-flash` |

Full troubleshooting: [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

---

## ✅ Checklist

Before running, make sure:
- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created with API key
- [ ] At least one `.md` file in `input/` folder
- [ ] Setup verified (`python verify_setup.py`)

---

## 📞 Quick Reference

| I want to... | Command |
|--------------|---------|
| Run it now | `python run.py` |
| Check setup | `python verify_setup.py` |
| Process many | `python batch_process.py` |
| Learn more | Read [README.md](README.md) |
| Fix problem | Read [TROUBLESHOOTING.md](TROUBLESHOOTING.md) |

---

## 🎉 You're Ready!

Everything is set up and ready to use. Just:

1. Add your API key to `.env`
2. Run `python verify_setup.py`
3. Run `python run.py`

**Happy question generating!** 🚀

---

📝 **Project Status**: ✅ Complete and Production Ready  
📚 **Documentation**: 8 comprehensive guides  
🔧 **Code**: ~1,500+ lines  
⏱️ **Setup Time**: ~5 minutes  

Need help? Check [INDEX.md](INDEX.md) for all documentation.
