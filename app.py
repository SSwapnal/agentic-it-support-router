import os
import requests
from dotenv import load_dotenv

load_dotenv()

class SupportAgent:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.url = "https://api.groq.com/openai/v1/chat/completions"
        self.model = "llama-3.3-70b-versatile"

    def _get_llm_response(self, messages):
        """Internal method to handle API communication."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0  # Crucial for QA: ensures deterministic output
        }
        response = requests.post(self.url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"].strip()

    def tool_kb_search(self, query):
        """Simulates a Retrieval-Augmented Knowledge Base."""
        query = query.lower()
        kb = {
            "password": "Use the company password reset portal.",
            "vpn": "Reconnect the VPN and restart your laptop.",
            "email": "Sign in to Outlook and complete MFA."
        }
        for key, val in kb.items():
            if key in query:
                return val
        return "No exact help found. Contact IT support."

    def tool_priority_check(self, query):
        """Deterministic priority logic based on user intent."""
        query = query.lower()
        if any(word in query for word in ["urgent", "critical", "ceo"]):
            return "HIGH"
        if any(word in query for word in ["issue", "error", "not working"]):
            return "MEDIUM"
        return "LOW"

    def run(self, user_query):
        """The main Agentic loop."""
        # 1. Routing step (LLM as Router)
        routing_prompt = [
            {"role": "system", "content": "Analyze query. Choose one: SEARCH_KB, CHECK_PRIORITY, DRAFT_REPLY. Return only the word."},
            {"role": "user", "content": user_query}
        ]
        
        decision = self._get_llm_response(routing_prompt).upper()
        print(f"[AGENT LOG] Chosen Route: {decision}")

        # 2. Tool Execution step
        if decision == "SEARCH_KB":
            return self.tool_kb_search(user_query)
        
        elif decision == "CHECK_PRIORITY":
            return f"Calculated Priority: {self.tool_priority_check(user_query)}"
        
        elif decision == "DRAFT_REPLY":
            kb_info = self.tool_kb_search(user_query)
            prio = self.tool_priority_check(user_query)
            return f"--- Support Draft ---\nPriority: {prio}\nResolution: {kb_info}\n--- End ---"
        
        return "Routing error. Please try again."