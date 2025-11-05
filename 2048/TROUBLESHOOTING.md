# Troubleshooting Guide

Common issues and their solutions for the Question Variation Generator.

## 🔍 Quick Diagnostics

Run the verification script first:
```bash
python verify_setup.py
```

This will identify most setup issues automatically.

---

## ❌ API & Authentication Issues

### Issue: "API key not found" or "GOOGLE_API_KEY not set"

**Symptoms:**
```
ValueError: GOOGLE_API_KEY not found. Please set it in .env file.
```

**Solution:**
1. Check if `.env` file exists:
   ```bash
   ls -la .env
   ```

2. If missing, create from template:
   ```bash
   cp .env.example .env
   ```

3. Edit `.env` and add your key:
   ```bash
   GOOGLE_API_KEY=AIzaSyD-your-actual-key-here
   ```

4. Verify it's set:
   ```bash
   cat .env
   ```

### Issue: "Invalid API key" or "401 Unauthorized"

**Symptoms:**
```
Error: 401 Unauthorized
google.auth.exceptions.RefreshError
```

**Solutions:**

1. **Check key validity:**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Verify your key is active
   - Generate a new key if needed

2. **Check for whitespace:**
   ```bash
   # .env file should have NO spaces around =
   GOOGLE_API_KEY=AIzaSyD...  # ✅ Correct
   GOOGLE_API_KEY = AIzaSyD... # ❌ Wrong
   ```

3. **Check for quotes:**
   ```bash
   GOOGLE_API_KEY=AIzaSyD...  # ✅ Correct (no quotes)
   GOOGLE_API_KEY="AIzaSyD..." # ❌ Wrong (with quotes)
   ```

### Issue: "Rate limit exceeded" or "Quota exceeded"

**Symptoms:**
```
Error: 429 Too Many Requests
```

**Solutions:**

1. **Wait and retry:**
   - Wait 60 seconds before retrying
   - Google has free tier limits

2. **Use batch processing with delays:**
   ```bash
   python batch_process.py  # Has built-in 2s delays
   ```

3. **Check your quota:**
   - Visit [Google Cloud Console](https://console.cloud.google.com)
   - Check API usage and quotas

4. **Reduce retry count temporarily:**
   Edit `config.py`:
   ```python
   MAX_RETRIES = 1  # Reduce from 3 to 1
   ```

---

## 🔧 Installation & Dependency Issues

### Issue: "ModuleNotFoundError: No module named 'langchain'"

**Symptoms:**
```
ModuleNotFoundError: No module named 'langchain'
ImportError: cannot import name 'ChatGoogleGenerativeAI'
```

**Solution:**
```bash
# Install all dependencies
pip install -r requirements.txt

# Or install specific missing package
pip install langchain langchain-google-genai langgraph python-dotenv
```

### Issue: "pip: command not found" or "Python version too old"

**Solution:**

1. **Check Python version:**
   ```bash
   python --version  # Should be 3.8+
   ```

2. **Try python3:**
   ```bash
   python3 --version
   python3 -m pip install -r requirements.txt
   ```

3. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Mac/Linux
   # or
   venv\Scripts\activate  # On Windows
   pip install -r requirements.txt
   ```

### Issue: "Dependency conflicts" or version issues

**Solution:**
```bash
# Create fresh virtual environment
python3 -m venv fresh_env
source fresh_env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 📁 File & Path Issues

### Issue: "No such file or directory: input/sample_question.md"

**Solution:**

1. **Check if input directory exists:**
   ```bash
   ls -la input/
   ```

2. **Create input directory if missing:**
   ```bash
   mkdir -p input
   ```

3. **Verify file exists:**
   ```bash
   ls input/*.md
   ```

4. **Create sample question if missing:**
   ```bash
   cat > input/sample_question.md << 'EOF'
   # Sample Question
   
   ## Question
   What is 2 + 2?
   
   ## Answer
   4
   EOF
   ```

### Issue: "Permission denied" when creating output files

**Solution:**
```bash
# Check permissions
ls -la output/

# Fix permissions
chmod -R u+w output/
mkdir -p output/successful_variations output/failed_variations
```

### Issue: "PromptTemplate file not found"

**Solution:**
```bash
# Verify prompts directory
ls -la prompts/

# Should contain 3 files:
# - plan_generation_prompt.txt
# - variation_generation_prompt.txt
# - scoring_prompt.txt

# If missing, you may need to re-download the project
```

---

## 🤖 Model & API Issues

### Issue: "Model gemini-2.0-flash-exp not found"

**Symptoms:**
```
Error: Model not found or not available
```

**Solution:**

Edit `config.py` and change model:
```python
# Try Gemini 1.5 Flash (stable)
MODEL_NAME = "gemini-1.5-flash"

# Or Gemini 1.5 Pro (better quality)
MODEL_NAME = "gemini-1.5-pro"
```

### Issue: "Context length exceeded" or "Token limit"

**Solution:**

1. **Shorten input questions:**
   - Keep questions concise
   - Remove unnecessary context

2. **Adjust temperature:**
   Edit `question_variation_generator.py`:
   ```python
   self.llm = ChatGoogleGenerativeAI(
       model=config.MODEL_NAME,
       google_api_key=config.GOOGLE_API_KEY,
       temperature=0.5  # Lower from 0.7
   )
   ```

---

## 📊 Scoring & Output Issues

### Issue: "All variations fail scoring" or consistently low scores

**Solutions:**

1. **Lower threshold temporarily:**
   Edit `config.py`:
   ```python
   SCORE_THRESHOLD = 6.0  # Lower from 7.0
   ```

2. **Check failed variations for patterns:**
   ```bash
   cat output/failed_variations/variation_*.md
   ```

3. **Review scoring feedback:**
   Look at `suggested_improvements` in failed variations

4. **Adjust scoring prompt:**
   Edit `prompts/scoring_prompt.txt` to be less strict

5. **Increase max retries:**
   Edit `config.py`:
   ```python
   MAX_RETRIES = 5  # Increase from 3
   ```

### Issue: "Cannot parse JSON from scoring response"

**Symptoms:**
```
Warning: Could not parse score JSON
```

**Solution:**

1. **Check scoring prompt format:**
   Ensure `prompts/scoring_prompt.txt` requests JSON format

2. **Manual test:**
   ```bash
   python sample.py  # Check if it works with examples
   ```

3. **Try different model:**
   ```python
   MODEL_NAME = "gemini-1.5-pro"  # Better at structured output
   ```

### Issue: "Empty variation generated"

**Solution:**

1. **Check input question quality:**
   - Ensure question is clear and complete
   - Include all necessary context

2. **Review variation generation prompt:**
   Edit `prompts/variation_generation_prompt.txt`

3. **Check model response:**
   Add debug output in `modify_wording_node()`:
   ```python
   print(f"DEBUG: Generated variation length: {len(variation)}")
   ```

---

## 🔄 Workflow & Logic Issues

### Issue: "Infinite loop" or "Stuck in retry"

**Symptoms:**
- Process keeps retrying
- Never reaches max retries

**Solution:**

1. **Check max retries is set:**
   ```python
   # config.py
   MAX_RETRIES = 3  # Must be set
   ```

2. **Add timeout (advanced):**
   Modify `decide_next_step()` to add time limit

3. **Kill process and check logs:**
   ```bash
   # Kill with Ctrl+C
   # Check last output for errors
   ```

### Issue: "State not updating" or "Same variation each time"

**Solution:**

1. **Clear cache:**
   ```bash
   rm -rf __pycache__/
   find . -name "*.pyc" -delete
   ```

2. **Restart Python interpreter:**
   ```bash
   # Exit and restart your Python session
   ```

3. **Check state immutability:**
   Ensure nodes return new state dict, not modify in-place

---

## 💻 Runtime Issues

### Issue: "Process killed" or "Out of memory"

**Solution:**

1. **Process one question at a time:**
   ```bash
   python run.py  # Instead of batch_process.py
   ```

2. **Reduce batch size:**
   Process questions in smaller groups

3. **Check system resources:**
   ```bash
   # Check memory usage
   top  # or htop on Linux
   ```

### Issue: "Slow performance" or "Takes too long"

**Expected Time:**
- Single question: 1-3 minutes (with retries: 3-5 minutes)
- Each retry adds ~1 minute

**Solutions:**

1. **Reduce max retries:**
   ```python
   MAX_RETRIES = 1  # Faster but less quality
   ```

2. **Use faster model:**
   ```python
   MODEL_NAME = "gemini-1.5-flash"  # Faster than Pro
   ```

3. **Check internet connection:**
   ```bash
   ping google.com
   ```

---

## 🐛 Debug Mode

### Enable verbose logging

Add to `question_variation_generator.py`:

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Add in nodes:
logger.debug(f"State: {state}")
```

### Check LLM responses

Add print statements:

```python
def generate_plan_node(self, state):
    # ... existing code ...
    response = chain.invoke(...)
    print(f"DEBUG - Plan response: {response.content[:200]}")
    # ... rest of code ...
```

### Test individual components

```python
# Test LLM connection
from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key="your_key")
print(llm.invoke("Hello"))
```

---

## 📋 Checklist for Common Setup Issues

Run through this checklist:

- [ ] Python 3.8+ installed (`python --version`)
- [ ] Dependencies installed (`pip list | grep langchain`)
- [ ] `.env` file exists (`ls -la .env`)
- [ ] API key in `.env` (`cat .env`)
- [ ] API key is valid (test at Google AI Studio)
- [ ] Input directory exists (`ls -la input/`)
- [ ] At least one `.md` file in input (`ls input/*.md`)
- [ ] Prompts directory exists (`ls -la prompts/`)
- [ ] All 3 prompt files present (`ls prompts/*.txt`)
- [ ] Output directory exists (`ls -la output/`)
- [ ] Write permissions on output (`touch output/test && rm output/test`)
- [ ] No firewall blocking Google API
- [ ] Internet connection working (`ping google.com`)

---

## 🆘 Still Having Issues?

### Get more help:

1. **Run verification script:**
   ```bash
   python verify_setup.py
   ```

2. **Check error messages carefully:**
   - Read the full error traceback
   - Note the exact file and line number
   - Check what the error message says

3. **Test with minimal example:**
   ```bash
   python sample.py  # Uncomment an example
   ```

4. **Check project structure:**
   ```bash
   tree .  # or ls -R
   ```

5. **Review logs:**
   - Check terminal output
   - Look for WARNING or ERROR messages
   - Note which step fails

### Common Error Patterns:

| Error Message Contains | Likely Cause | Section to Check |
|------------------------|--------------|------------------|
| "API key" | Authentication | API & Authentication Issues |
| "Module" or "Import" | Dependencies | Installation & Dependency Issues |
| "File not found" | Missing files | File & Path Issues |
| "Model not found" | Model name | Model & API Issues |
| "JSON" or "parse" | Scoring issues | Scoring & Output Issues |
| "429" or "quota" | Rate limiting | API & Authentication Issues |
| "Timeout" or "slow" | Performance | Runtime Issues |

---

## 📞 Support Resources

- **Google AI Studio**: https://makersuite.google.com
- **LangChain Docs**: https://python.langchain.com
- **LangGraph Docs**: https://langchain-ai.github.io/langgraph/

---

**Last Updated**: November 2024
