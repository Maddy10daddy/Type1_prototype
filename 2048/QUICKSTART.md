# Quick Start Guide

Get up and running with the Question Variation Generator in 5 minutes!

## 📦 Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `langchain` - LLM application framework
- `langchain-google-genai` - Google Gemini integration
- `langgraph` - Graph-based workflow engine
- `python-dotenv` - Environment variable management
- `google-generativeai` - Google AI SDK

## 🔑 Step 2: Configure API Key

### Get Your Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Copy the generated key

### Add to Environment File

```bash
# Create .env file from template
cp .env.example .env
```

Edit `.env` and replace the placeholder:

```bash
GOOGLE_API_KEY=AIzaSyD-your-actual-key-here
```

> ⚠️ **Important**: Never commit your `.env` file to version control!

## ✅ Step 3: Verify Setup

Run the verification script to check everything is configured:

```bash
python verify_setup.py
```

You should see all checks passing:

```
🔍 SETUP VERIFICATION
  Checking Environment file (.env)... ✅ Found
  Checking API key configuration... ✅ Configured
  Checking Python dependencies... ✅ All installed
  Checking Required directories... ✅ All present
  Checking Prompt template files... ✅ All 3 prompt files present
  Checking Input markdown files... ✅ Found 1 file(s)

✅ ALL CHECKS PASSED (6/6)
🚀 You're ready to run the generator!
```

## 🎯 Step 4: Run Your First Generation

### Option A: Interactive Runner (Recommended)

```bash
python run.py
```

This will:
- Show available input files
- Let you select which question to process
- Display progress in real-time
- Show a summary at the end

### Option B: Direct Execution

```bash
python question_variation_generator.py
```

This will process the default sample question.

## 📊 Step 5: Check Results

### Successful Variations

Located in `output/successful_variations/`

```bash
ls -la output/successful_variations/
```

Each file contains:
- ✅ Status and metadata
- 📝 Original question
- 🔄 Generated variation
- 📈 Complete scoring details
- 📋 Plan used

### Failed Variations

Located in `output/failed_variations/`

These are variations that didn't meet the threshold after max retries. Review them to:
- Understand what went wrong
- Adjust prompts if needed
- Lower threshold if too strict

## 🎨 Customization (Optional)

### Adjust Scoring Threshold

Edit `config.py`:

```python
SCORE_THRESHOLD = 7.0  # Lower to 6.0 or 6.5 if too strict
```

### Modify Max Retries

```python
MAX_RETRIES = 3  # Increase to 5 for more attempts
```

### Change Model

```python
MODEL_NAME = "gemini-1.5-pro"  # Use Pro model for better quality
```

### Customize Prompts

Edit files in `prompts/` directory:
- `plan_generation_prompt.txt` - How plans are created
- `variation_generation_prompt.txt` - How variations are written
- `scoring_prompt.txt` - Evaluation criteria

## 📝 Create Your Own Questions

### 1. Create Input File

Create a new markdown file in `input/` directory:

```bash
touch input/my_question.md
```

### 2. Add Your Question

```markdown
# My Question Title

## Question
[Write your question here with all details]

## Options (if applicable)
- Option A: First choice
- Option B: Second choice
- Option C: Third choice
- Option D: Fourth choice

## Answer (optional)
[Correct answer or solution]
```

### 3. Run Generator

```bash
python run.py
```

Select your new question from the list.

## 🔄 Example Workflow

```bash
# 1. Verify everything is set up
python verify_setup.py

# 2. Run the generator
python run.py

# 3. Check the output
cat output/successful_variations/variation_*.md

# 4. Process another question
python run.py
```

## 💡 Tips for Best Results

### 1. **Write Clear Input Questions**
- Be specific and detailed
- Include all necessary context
- Format consistently

### 2. **Review Failed Variations**
- Check `output/failed_variations/`
- Read the feedback in scoring details
- Adjust prompts if pattern emerges

### 3. **Iterate on Prompts**
- Prompts are in plain text - easy to modify
- Test changes with sample questions
- Keep backups of working prompts

### 4. **Monitor API Usage**
- Each generation makes 3-9 API calls (depending on retries)
- Check your Google Cloud quota
- Consider using Gemini 1.5 Flash for lower cost

### 5. **Batch Processing**
- Create multiple input files
- Run them sequentially
- Compare results across variations

## 🐛 Common Issues

### "API key not found"

**Solution**: Ensure `.env` file exists and contains valid key

```bash
cat .env  # Should show GOOGLE_API_KEY=your_key
```

### "Model not found" or "gemini-2.0-flash-exp"

**Solution**: Update model name in `config.py`

```python
MODEL_NAME = "gemini-1.5-flash"  # Stable version
```

### "Low scores consistently"

**Solution**: 
1. Review failed variations for patterns
2. Adjust prompts to emphasize weak areas
3. Consider lowering `SCORE_THRESHOLD` slightly

### "Import Error" or "Module not found"

**Solution**: Reinstall dependencies

```bash
pip install --upgrade -r requirements.txt
```

## 📚 Next Steps

1. **Read the full README**: `README.md`
2. **Understand the workflow**: `WORKFLOW.md`
3. **Experiment with prompts**: `prompts/` directory
4. **Process your questions**: Create files in `input/`
5. **Share feedback**: Improve the system based on results

## 🚀 You're All Set!

Start generating copyright-safe question variations with:

```bash
python run.py
```

Happy generating! 🎉
