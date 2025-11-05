# Workflow Diagram Explanation

## Overview
This document explains the LangGraph workflow for the Question Variation Generator.

## Graph Structure

```
┌─────────────────┐
│     INPUT       │
│  (Markdown file)│
└────────┬────────┘
         │
         ▼
┌─────────────────────┐
│  Generate a Plan    │◄──────────┐
│  (LLM Call #1)      │           │
└──────────┬──────────┘           │
           │                       │
           ▼                       │
┌─────────────────────┐           │
│ Modify Wordings Of  │           │
│     Question        │           │
│  (LLM Call #2)      │           │
└──────────┬──────────┘           │
           │                       │
           ▼                       │
┌─────────────────────┐           │
│  Generate a Score   │           │
│ With Suggested      │           │
│     Change          │           │
│  (LLM Call #3)      │           │
└──────────┬──────────┘           │
           │                       │
           ▼                       │
      ┌────────┐                  │
      │Score > │  NO              │
      │Threshold?├─────────────────┘
      └───┬────┘                  
          │ YES                   
          ▼                       
    ┌──────────┐                 
    │  OUTPUT  │                 
    │ (Success │                 
    │  /Failed)│                 
    └──────────┘                 
```

## Node Descriptions

### 1. **Input Node**
- **Type**: Entry point
- **Input**: Markdown file containing the original question
- **Output**: GraphState with `original_question` populated

### 2. **Generate a Plan Node**
- **Type**: LLM Call #1
- **Function**: `generate_plan_node()`
- **LLM Used**: Gemini 2.0 Flash
- **Prompt Template**: `prompts/plan_generation_prompt.txt`
- **Purpose**: 
  - Analyzes the original question
  - Creates a detailed strategy for variation
  - On retry: Incorporates feedback from previous scoring
- **Output**: 
  - `plan`: Detailed strategy for creating variation
  - `iteration`: Incremented iteration counter

### 3. **Modify Wordings Of Question Node**
- **Type**: LLM Call #2
- **Function**: `modify_wording_node()`
- **LLM Used**: Gemini 2.0 Flash
- **Prompt Template**: `prompts/variation_generation_prompt.txt`
- **Purpose**: 
  - Takes the plan and original question
  - Generates a Type 1 variation with different wording
  - Maintains core concept and difficulty
- **Output**: 
  - `variation`: The generated question variation

### 4. **Generate a Score With Suggested Change Node**
- **Type**: LLM Call #3
- **Function**: `score_variation_node()`
- **LLM Used**: Gemini 2.0 Flash
- **Prompt Template**: `prompts/scoring_prompt.txt`
- **Purpose**: 
  - Evaluates the variation against multiple criteria
  - Provides detailed scoring breakdown
  - Suggests improvements if below threshold
- **Output**: 
  - `score_result`: JSON object containing:
    - `overall_score`: 0-10 rating
    - `copyright_safety`: Sub-scores and comments
    - `concept_preservation`: Sub-scores and comments
    - `quality_clarity`: Sub-scores and comments
    - `structural_integrity`: Sub-scores and comments
    - `passes_threshold`: Boolean flag
    - `suggested_improvements`: Feedback for retry

### 5. **Conditional Edge: Score > Threshold?**
- **Type**: Decision node
- **Function**: `decide_next_step()`
- **Logic**:
  ```python
  if score >= threshold:
      return "success"
  elif iteration >= max_retries:
      return "failed"
  else:
      return "retry"
  ```
- **Branches**:
  - **YES (Success)**: Proceed to output
  - **NO (Retry)**: Loop back to "Generate a Plan" with feedback
  - **MAX RETRIES**: Save as failed and proceed to output

### 6. **Save Output Node**
- **Type**: Output node
- **Function**: `save_output_node()`
- **Purpose**: 
  - Saves the variation to appropriate directory
  - Creates comprehensive markdown report
  - Includes all metadata, scores, and plans
- **Output Locations**:
  - **Success**: `output/successful_variations/variation_[timestamp].md`
  - **Failed**: `output/failed_variations/variation_[timestamp].md`

## State Management

The `GraphState` TypedDict maintains:

```python
{
    "original_question": str,    # Input question from markdown
    "plan": str,                  # Generated plan for variation
    "variation": str,             # Generated question variation
    "score_result": dict,         # Complete scoring information
    "iteration": int,             # Current iteration number
    "status": str,                # Final status (SUCCESS/FAILED)
    "messages": list              # LangChain message history
}
```

## Feedback Loop Mechanism

When a variation fails to meet the threshold:

1. The `score_result` with `suggested_improvements` is retained in state
2. Control returns to **Generate a Plan** node
3. The plan generation prompt receives:
   - Original question (unchanged)
   - Previous score
   - Specific feedback and suggestions
   - Current iteration number
4. A new, improved plan is created
5. Process continues with the new plan

This loop continues until:
- Score meets threshold (SUCCESS)
- Max retries reached (FAILED but saved for review)

## Scoring Criteria Breakdown

| Criterion | Weight | Sub-criteria |
|-----------|--------|--------------|
| Copyright Safety | 30% | • No copied phrases<br>• Linguistic distance<br>• Independent expression |
| Concept Preservation | 30% | • Same core concept<br>• Equivalent difficulty<br>• Same objectives |
| Quality & Clarity | 20% | • Clear wording<br>• Professional tone<br>• Grammar |
| Structural Integrity | 20% | • Question structure<br>• Logical flow<br>• Completeness |

**Overall Score** = Weighted average of all criteria

**Threshold Check**: `overall_score >= SCORE_THRESHOLD` (default: 7.0/10)

## Configuration Parameters

Adjustable in `config.py`:

- `MODEL_NAME`: Gemini model version
- `SCORE_THRESHOLD`: Minimum passing score (0-10)
- `MAX_RETRIES`: Maximum iteration attempts
- Directory paths for input/output

## Example Flow

**Scenario**: Generate variation that passes on second attempt

```
1. Load question → iteration = 0
2. Generate Plan → iteration = 1
3. Modify Wording → variation created
4. Score Variation → score = 6.5/10 (FAIL)
5. Decision → Retry (iteration < max_retries)
6. Generate Plan → iteration = 2, with feedback
7. Modify Wording → improved variation
8. Score Variation → score = 8.2/10 (PASS)
9. Decision → Success
10. Save Output → successful_variations/
```

## Extensibility

The workflow can be extended with:
- Additional validation nodes
- Multiple scoring models (consensus)
- Human-in-the-loop approval
- Batch processing of multiple questions
- Custom scoring criteria per question type
