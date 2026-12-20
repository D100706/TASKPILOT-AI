# TASKPILOT AI — Intelligent Task Automation Agent

A beginner-friendly starter project for an AI Agent & Automation System assignment.

## Current starter features
- Streamlit user interface
- Basic task routing
- Safe arithmetic calculator (AST-based; does not use `eval`)
- Text-file reader restricted to the `data/` folder
- JSON execution history
- Error handling and execution-step display

## Requirements
- Python 3.10+
- VS Code
- (Optional for the next phase) Groq API key

## Setup on Windows PowerShell

```powershell
cd TASKPILOT_AI
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
streamlit run app.py
```

The app will open in your browser, usually at `http://localhost:8501`.

## Try these instructions
- `Calculate 125 * 8`
- `What is (45 + 55) / 2?`
- `Read file: sample.txt`

For file reading, place `.txt` files inside the `data` folder.

## Configure Groq
1. Create an API key in your Groq account.
2. Open `.env`.
3. Replace `your_groq_api_key_here` with your key.
4. Never upload `.env` to GitHub.

Note: This starter includes the environment-variable placeholder, but the full Groq-based AI planner and web-search integration are planned next steps and are not yet implemented.

## Project structure

```text
TASKPILOT_AI/
├── app.py
├── agent.py
├── tools.py
├── history.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── data/
    └── sample.txt
```

## Assignment development roadmap
1. Add Groq-based task planning that returns structured subtasks.
2. Add web-search API integration.
3. Add a tool registry and sequential task execution.
4. Add retry logic, timeouts, and clearer failure recovery.
5. Add screenshots, architecture documentation, and demo video.

## Safety
The file reader only reads `.txt` files from `data/`. The calculator evaluates a restricted arithmetic syntax tree. Review any new tools before allowing them to execute external actions.
