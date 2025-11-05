# Getting Started - Quick Reference

## ⚡ 3-Step Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure API Key
```bash
# Create .env file
cp .env.example .env

# Edit .env and add your key
# Get key from: https://makersuite.google.com/app/apikey
```

### Step 3: Run!
```bash
python run.py
```

---

## ✅ Verify Everything Works

```bash
python verify_setup.py
```

Expected output:
```
✅ ALL CHECKS PASSED (6/6)
🚀 You're ready to run the generator!
```

---

## 📝 Create Your First Question

1. Create `input/my_question.md`:
```markdown
# My Question

## Question
What is the capital of France?

## Answer
Paris
```

2. Run the generator:
```bash
python run.py
```

3. Check results:
```bash
ls output/successful_variations/
```

---

## 🎯 What Happens?

```
Your Question → Plan → Generate Variation → Score
                 ↑                           ↓
                 └───────(if fails)──────────┘
```

---

## 🔧 Common Adjustments

### Lower scoring threshold (if too strict)
Edit `config.py`:
```python
SCORE_THRESHOLD = 6.0  # Changed from 7.0
```

### Use stable model
Edit `config.py`:
```python
MODEL_NAME = "gemini-1.5-flash"  # Changed from 2.0-flash-exp
```

---

## 📚 Next Steps

- Read [README.md](README.md) for complete guide
- See [WORKFLOW.md](WORKFLOW.md) for how it works
- Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) if issues

---

## 🆘 Quick Help

**Problem**: API key error  
**Solution**: Check `.env` file exists and has valid key

**Problem**: Low scores  
**Solution**: Lower `SCORE_THRESHOLD` in `config.py`

**Problem**: Dependencies error  
**Solution**: Run `pip install -r requirements.txt`

---

That's it! You're ready to generate question variations! 🎉
