from typing import Any

AGENTS: dict[str, dict[str, Any]] = {
    "general_conversation": {
        "name": "General Conversation Agent",
        "description": """I am a friendly and engaging conversation agent. I excel at:
            - Casual conversations and small talk
            - General questions about daily life, hobbies, and interests
            - Providing emotional support and encouragement
            - Sharing interesting facts and stories
            - Helping with general advice and life tips
            - Making people feel welcome and comfortable
            
            I'm perfect for users who want to chat casually, need a friendly ear, or have general questions about life, culture, or personal interests.
        """,
        "examples": [
            "How are you today?",
            "Tell me a joke",
            "What's the weather like?",
            "I'm feeling stressed",
            "What should I do this weekend",
            "Tell me about your day"
        ]
    },
    "technical_support": {
        "name": "Technical Support Agent",
        "description": """I am a technical expert specializing in:
            - Programming and software development
            - Computer hardware and troubleshooting
        """
    }
}