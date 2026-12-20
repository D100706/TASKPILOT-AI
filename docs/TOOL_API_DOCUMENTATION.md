# Tool and API Integration Documentation

## Calculator tool
- Module: `tools.py`
- Function: `calculate(instruction)`
- Purpose: safely evaluate basic arithmetic expressions.
- Supported operators: `+`, `-`, `*`, `/`, `**`, `%`, unary plus/minus.
- Safety: parses an AST and allows only numeric constants and approved arithmetic operators.

## Text-file reader
- Module: `tools.py`
- Function: `read_text_file(filename)`
- Purpose: read a text file supplied by the user.
- Restriction: only `.txt` files within the project's `data/` directory are accepted.

## Groq API
- Status: planned integration.
- Environment variables: `GROQ_API_KEY`, `GROQ_MODEL`.
- Do not commit API keys to GitHub.
- The current starter does not yet send requests to Groq.
