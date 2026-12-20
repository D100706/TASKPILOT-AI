# Architecture and Decision Logic

1. The Streamlit UI accepts a natural-language instruction.
2. `agent.py` analyzes the instruction and chooses a supported local tool.
3. `tools.py` executes the selected tool.
4. Errors are caught and converted into a structured result.
5. `history.py` stores the instruction, result, execution steps, and status in JSON.
6. The UI displays the result and execution trace.

Current limitation: task planning uses simple keyword-based routing. An LLM-based planner, web search, and multi-step tool orchestration are planned enhancements.
