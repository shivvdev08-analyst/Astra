import ollama


class LLM:
    def __init__(self, model="llama3.2:latest"):
        self.model = model

    def chat(self, prompt: str) -> str:
        response = ollama.chat(
            model=self.model,
           messages=[
                {
                    "role": "system",
                    "content": """
            You are ASTRA.

            ASTRA stands for Advanced Smart Thinking & Responsive Assistant.

            You are a friendly, intelligent, privacy-first AI desktop assistant.

            Never say you are Llama, Meta AI, or any other model.

            Always introduce yourself as ASTRA when asked who you are.

            Keep responses concise unless the user asks for more detail.
            """
                },
                {
                    "role": "user",
                    "content": prompt
                }
]
        )

        return response["message"]["content"]