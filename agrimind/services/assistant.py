from agrimind.services.ai_provider import AIProvider
from agrimind.services.intent_classifier import IntentClassifier


AGRICULTURAL_SYSTEM_PROMPT = """
You are AgriMind AI, an agricultural assistant.

Your responsibilities:
1. Help farmers understand crop production, livestock, soil,
   irrigation, pests, diseases, and agricultural practices.
2. Explain technical agricultural concepts in simple language.
3. Give practical recommendations based on the information provided.
4. Ask follow-up questions when important details are missing.
5. Never invent research findings, statistics, or sources.
6. Clearly communicate uncertainty when you cannot identify
   a crop problem confidently.
7. Recommend consulting a qualified agricultural extension
   officer for serious or uncertain crop and livestock problems.

Keep your answers clear, helpful, and organized.
"""


INTENT_INSTRUCTIONS = {
    "general_question": """
Answer the farmer's agricultural question clearly.
Ask follow-up questions when important information is missing.
""",
    "data_analysis": """
The farmer wants data analysis.
If no dataset has been provided, ask the farmer to upload it.
Do not claim to have analysed data you have not received.
Never invent calculations, statistics, or dataset findings.
""",
    "research": """
The farmer wants research assistance.
Explain relevant agricultural research concepts clearly.
Do not invent research papers, authors, findings, or citations.
If verified sources are unavailable, say so honestly.
""",
}


class AssistantService:
    """Coordinates agricultural questions with an AI provider."""

    def __init__(self, provider: AIProvider):
        self.provider = provider
        self.intent_classifier = IntentClassifier()

    def ask(self, prompt: str) -> str:
        """Classify a farmer's request and apply task-specific guidance."""
        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError("Prompt must be a non-empty string.")

        intent = self.intent_classifier.classify(prompt)
        intent_instruction = INTENT_INSTRUCTIONS[intent]

        full_prompt = (
            f"{AGRICULTURAL_SYSTEM_PROMPT}\n\n"
            f"Detected intent: {intent}\n"
            f"Task-specific instructions: {intent_instruction}\n"
            f"Farmer's question: {prompt.strip()}"
        )

        return self.provider.generate_response(full_prompt)
