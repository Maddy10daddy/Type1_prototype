"""
Question Variation Generator using LangGraph
Creates Type 1 variations of questions with copyright safety checks.
"""

import json
import os
import re
from typing import TypedDict, Annotated, Literal
from datetime import datetime

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages

import config


class GraphState(TypedDict):
    """State definition for the question variation workflow."""
    original_question: str
    original_solution: str
    original_options: list[str]
    plan: str
    variation: str
    variation_solution: str
    variation_options: list[str]
    score_result: dict
    iteration: int
    status: str
    messages: Annotated[list, add_messages]


class QuestionVariationGenerator:
    """Main class for generating question variations using LangGraph."""
    
    def __init__(self):
        """Initialize the generator with LLM and prompts."""
        if not config.GOOGLE_API_KEY:
            raise ValueError("GOOGLE_API_KEY not found. Please set it in .env file.")
        
        # Initialize the LLM
        self.llm = ChatGoogleGenerativeAI(
            model=config.MODEL_NAME,
            google_api_key=config.GOOGLE_API_KEY,
            temperature=0.7
        )
        
        # Load prompt templates
        self.plan_prompt = self._load_prompt("plan_generation_prompt.txt")
        self.variation_prompt = self._load_prompt("variation_generation_prompt.txt")
        self.scoring_prompt = self._load_prompt("scoring_prompt.txt")
        
        # Create output directories
        os.makedirs(config.SUCCESSFUL_VARIATIONS_DIR, exist_ok=True)
        os.makedirs(config.FAILED_VARIATIONS_DIR, exist_ok=True)
        
        # Build the graph
        self.workflow = self._build_graph()
    
    def _load_prompt(self, filename: str) -> str:
        """Load a prompt template from file."""
        filepath = os.path.join(config.PROMPTS_DIR, filename)
        with open(filepath, 'r') as f:
            return f.read()
    
    def _build_graph(self) -> StateGraph:
        """Build the LangGraph workflow."""
        workflow = StateGraph(GraphState)
        
        # Add nodes
        workflow.add_node("generate_plan", self.generate_plan_node)
        workflow.add_node("modify_wording", self.modify_wording_node)
        workflow.add_node("score_variation", self.score_variation_node)
        workflow.add_node("save_output", self.save_output_node)
        
        # Set entry point
        workflow.set_entry_point("generate_plan")
        
        # Add edges
        workflow.add_edge("generate_plan", "modify_wording")
        workflow.add_edge("modify_wording", "score_variation")
        
        # Conditional edge based on scoring
        workflow.add_conditional_edges(
            "score_variation",
            self.decide_next_step,
            {
                "retry": "generate_plan",
                "success": "save_output",
                "failed": "save_output"
            }
        )
        
        workflow.add_edge("save_output", END)
        
        return workflow.compile()
    
    def generate_plan_node(self, state: GraphState) -> GraphState:
        """Generate a plan for creating the question variation."""
        print("\n🎯 Generating plan...")
        
        # Create chat prompt
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.plan_prompt),
            ("user", "Original Question:\n{question}\n\n{iteration_context}")
        ])
        
        # Add iteration context if this is a retry
        iteration_context = ""
        if state.get("iteration", 0) > 0 and state.get("score_result"):
            iteration_context = f"""
Previous Attempt Failed. Score: {state['score_result'].get('overall_score', 0)}/10

Feedback:
{state['score_result'].get('suggested_improvements', 'No specific feedback')}

Please create an improved plan addressing these issues.
"""
        
        # Generate plan
        chain = prompt | self.llm
        response = chain.invoke({
            "question": state["original_question"],
            "iteration_context": iteration_context
        })
        
        plan = response.content
        print(f"✓ Plan generated (Iteration {state.get('iteration', 0) + 1})")
        
        return {
            **state,
            "plan": plan,
            "iteration": state.get("iteration", 0) + 1
        }
    
    def modify_wording_node(self, state: GraphState) -> GraphState:
        """Generate the question, solution, and options variation based on the plan."""
        print("\n✍️  Generating variation...")
        
        # Create chat prompt
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.variation_prompt),
            ("user", """Original Question:
{question}

Original Solution:
{solution}

Original Options:
{options}

Plan to Follow:
{plan}

Generate the variations now:""")
        ])
        
        # Generate variation
        chain = prompt | self.llm
        response = chain.invoke({
            "question": state["original_question"],
            "solution": state["original_solution"],
            "options": "\n".join([f"- {opt}" for opt in state["original_options"]]),
            "plan": state["plan"]
        })
        
        # Parse response
        variation_text = response.content
        print(f"Generated variation text:\n{variation_text}")
        
        # Extract variations with robust patterns
        question_var = ""
        solution_var = ""
        options_var = []
        
        try:
            # Question variation
            question_match = re.search(r"\*\*Question Variation:\*\*\s*(.*?)(\n\n\*\*|$)", variation_text, re.DOTALL | re.IGNORECASE)
            if question_match:
                question_var = question_match.group(1).strip()
            
            # Solution variation
            solution_match = re.search(r"\*\*Solution Variation:\*\*\s*(.*?)(\n\n\*\*|$)", variation_text, re.DOTALL | re.IGNORECASE)
            if solution_match:
                solution_var = solution_match.group(1).strip()
            
            # Options variation
            options_match = re.search(r"\*\*Options Variation:\*\*\s*([\s\S]*?)(\n\n\*\*|$)", variation_text, re.DOTALL | re.IGNORECASE)
            if options_match:
                options_text = options_match.group(1)
                options_var = [opt.strip() for opt in re.split(r"\n-|", options_text) if opt.strip()]
        except Exception as e:
            print(f"⚠️  Error parsing variations: {e}")
        
        # Validate we got all variations
        if not question_var:
            print("❌ Failed to extract question variation")
            question_var = "[ERROR: Question variation not found]"
        if not solution_var:
            print("❌ Failed to extract solution variation")
            solution_var = "[ERROR: Solution variation not found]"
        if not options_var:
            print("❌ Failed to extract options variation")
            options_var = ["[ERROR: Options variation not found]"]
        
        return {
            **state,
            "variation": question_var,
            "variation_solution": solution_var,
            "variation_options": options_var
        }
    
    def score_variation_node(self, state: GraphState) -> GraphState:
        """Score the generated variation."""
        print("\n📊 Scoring variation...")
        
        # Create chat prompt
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.scoring_prompt),
            ("user", """Original Question:
{original_question}

Original Solution:
{original_solution}

Original Options:
{original_options}

Generated Question Variation:
{variation_question}

Generated Solution Variation:
{variation_solution}

Generated Options Variation:
{variation_options}""")
        ])
        
        # Generate score
        chain = prompt | self.llm
        response = chain.invoke({
            "original_question": state["original_question"],
            "original_solution": state["original_solution"],
            "original_options": "\n".join([f"- {opt}" for opt in state["original_options"]]),
            "variation_question": state["variation"],
            "variation_solution": state["variation_solution"],
            "variation_options": "\n".join([f"- {opt}" for opt in state["variation_options"]])
        })
        
        # Parse response
        try:
            score_result = json.loads(response.content)
        except json.JSONDecodeError:
            print("⚠️  Failed to parse scoring response. Using default.")
            score_result = {
                "overall_score": 0,
                "passes_threshold": False,
                "suggested_improvements": "Failed to parse scoring response"
            }
        
        return {
            **state,
            "score_result": score_result
        }
    
    def decide_next_step(self, state: GraphState) -> Literal["retry", "success", "failed"]:
        """Decide whether to retry, succeed, or fail based on score and iteration count."""
        score_result = state.get("score_result", {})
        iteration = state.get("iteration", 0)
        
        if score_result.get("passes_threshold", False):
            return "success"
        elif iteration >= config.MAX_RETRIES:
            print(f"\n⚠️  Max retries ({config.MAX_RETRIES}) reached. Saving as failed.")
            return "failed"
        else:
            print(f"\n🔄 Retrying... (Attempt {iteration + 1}/{config.MAX_RETRIES})")
            return "retry"
    
    def save_output_node(self, state: GraphState) -> GraphState:
        """Save the output to appropriate directory."""
        print("\n💾 Saving output...")
        
        score_result = state.get("score_result", {})
        passes = score_result.get("passes_threshold", False)
        
        # Determine output directory and status
        if passes:
            output_dir = config.SUCCESSFUL_VARIATIONS_DIR
            status = "SUCCESS"
            print("✅ Variation passed! Saving to successful_variations/")
        else:
            output_dir = config.FAILED_VARIATIONS_DIR
            status = "FAILED"
            print("❌ Variation failed. Saving to failed_variations/")
        
        # Create filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"variation_{timestamp}.md"
        filepath = os.path.join(output_dir, filename)
        
        # Create output content
        output_content = f"""# Question Variation - {status}

**Generated**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Iterations**: {state.get('iteration', 0)}
**Score**: {score_result.get('overall_score', 0)}/10

---

## Original Question

{state['original_question']}

---

## Generated Question Variation

{state['variation']}

---

## Original Solution

{state['original_solution']}

---

## Generated Solution Variation

{state['variation_solution']}

---

## Original Options

{''.join([f'- {opt}\n' for opt in state['original_options']])}

---

## Generated Options Variation

{''.join([f'- {opt}\n' for opt in state['variation_options']])}

---

## Scoring Details

```json
{json.dumps(score_result, indent=2)}
```

---

## Plan Used

{state['plan']}
"""
        
        # Save to file
        with open(filepath, 'w') as f:
            f.write(output_content)
        
        print(f"✓ Saved to: {filepath}")
        
        return {
            **state,
            "status": status
        }
    
    def generate_variation(self, question_file: str) -> dict:
        """
        Main method to generate a question variation.
        
        Args:
            question_file: Path to markdown file containing the original question
            
        Returns:
            dict: Final state of the workflow
        """
        print(f"\n{'='*60}")
        print("🚀 Starting Question Variation Generation")
        print(f"{'='*60}\n")
        
        # Read input question
        with open(question_file, 'r') as f:
            content = f.read()
        
        # Parse sections
        sections = re.split(r'^##\\s+', content, flags=re.MULTILINE)
        
        # Initialize state
        initial_state = {
            "original_question": "",
            "original_solution": "",
            "original_options": [],
            "plan": "",
            "variation": "",
            "variation_solution": "",
            "variation_options": [],
            "score_result": {},
            "iteration": 0,
            "status": "",
            "messages": []
        }
        
        # Extract content
        for section in sections:
            if section.lower().startswith("question"):
                initial_state["original_question"] = section.replace("Question", "", 1).strip()
            elif section.lower().startswith("answer"):
                initial_state["original_solution"] = section.replace("Answer", "", 1).strip()
            elif section.lower().startswith("options"):
                options = [line.strip() for line in section.replace("Options", "", 1).split('\n') if line.strip()]
                initial_state["original_options"] = options
        
        print(f"📖 Loaded question from: {question_file}")
        
        # Run the workflow
        final_state = self.workflow.invoke(initial_state)
        
        print(f"\n{'='*60}")
        print(f"✨ Generation Complete - Status: {final_state['status']}")
        print(f"{'='*60}\n")
        
        return final_state


def main():
    """Main entry point for the script."""
    # Initialize generator
    generator = QuestionVariationGenerator()
    
    # Process sample question
    input_file = os.path.join(config.INPUT_DIR, "sample_question.md")
    
    if not os.path.exists(input_file):
        print(f"❌ Error: Input file not found: {input_file}")
        print("Please create an input question markdown file.")
        return
    
    # Generate variation
    result = generator.generate_variation(input_file)
    
    print("\n📈 Summary:")
    print(f"  Status: {result['status']}")
    print(f"  Iterations: {result['iteration']}")
    print(f"  Final Score: {result['score_result'].get('overall_score', 0)}/10")


if __name__ == "__main__":
    main()
