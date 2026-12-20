import os
from tools import calculate, read_text_file

def run_agent(instruction: str) -> dict:
    """Simple rule-based agent starter. Add an LLM planner in the next phase."""
    steps = ["Received and analyzed the instruction."]
    text = instruction.lower()

    try:
        if any(word in text for word in ["calculate", "compute", "what is", "multiply", "add", "subtract"]):
            value = calculate(instruction)
            steps.append("Selected the calculator tool.")
            steps.append("Executed the calculation and collected the result.")
            return {"status": "success", "answer": f"Calculation result: {value}", "steps": steps}

        if "read file" in text or "open file" in text:
            # The user must specify a path inside the project data folder.
            name = instruction.split(":", 1)[-1].strip()
            content = read_text_file(name)
            steps.append("Selected the text-file reader tool.")
            steps.append("Read the requested text file.")
            return {"status": "success", "answer": content, "steps": steps}

        steps.append("No matching local tool was identified.")
        api_key = os.getenv("GROQ_API_KEY")
        if api_key:
            steps.append("AI planning integration is configured but not yet implemented in this starter.")
            return {"status": "error", "answer": "The Groq key is configured. Complete the LLM planner integration in the next development step.", "steps": steps}

        return {
            "status": "error",
            "answer": "I can currently perform calculator tasks and read text files. Add a GROQ_API_KEY and implement the AI planner to handle general instructions.",
            "steps": steps
        }
    except Exception as exc:
        steps.append(f"Execution failed: {type(exc).__name__}")
        return {"status": "error", "answer": f"Task failed: {exc}", "steps": steps}
