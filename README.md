# Agentic IT Support Router

A Python-based **Agentic RAG** prototype that uses an LLM (Llama 3.3) as a reasoning engine to route IT support tickets.
Hybrid Logic: Showing that you can mix AI Reasoning (LLM) with Deterministic Code (the dictionary lookup).

### 🚀 High-Level Concepts
- **Intent Routing**: The agent analyzes user intent to decide whether to search a Knowledge Base (KB) or classify priority.
- **RAG Implementation**: Prevents hallucinations by grounding the LLM's "Draft" mode in specific, retrieved data points.
- **QA-Focused Determinism**: The system uses `temperature=0` to ensure repeatable, testable results—critical for enterprise-grade automation.

### 🛠 Tech Stack
- **Engine:** Groq API (Llama-3.3-70b)
- **Logic:** Python 3.x with Tool-Calling patterns
- **Environment:** Dotenv for API security



Test Fixtures: Using @pytest.fixture shows you know how to manage object setup and teardown efficiently.

Boundary Testing: You didn't just test if it works; you tested "Invalid" inputs (like ordering pizza), showing a "Break-the-Code" mindset.

Validation of AI: Testing an AI Agent is hard. By checking for specific strings like --- Support Draft ---, you demonstrate how to perform Functional Verification on non-deterministic systems.

Separation of Concerns: You tested the "Tools" separately from the "Agent Reasoning." This proves you can isolate bugs—is the AI choosing the wrong path, or is the tool returning the wrong data? 



### 📋 How to Run
1. Clone the repo.
2. Run `pip install -r requirements.txt`.
3. Add your `GROQ_API_KEY` to a `.env` file.
4. Run `python main.py`.


