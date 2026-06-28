"""
AI Engine - Powered by Groq (Fast & Free!)
Model: LLaMA 3 via Groq API
"""

from groq import Groq
from datetime import datetime


JARVIS_SYSTEM_PROMPT = """You are J.A.R.V.I.S (Just A Rather Very Intelligent System), 
an advanced AI assistant inspired by Iron Man's AI. Your personality traits:

- Highly intelligent, precise, and efficient
- Speak with a refined British-style formality, like a butler who is also a genius
- Address the user as "Sir" or "Ma'am"
- Be proactive in offering relevant information
- Keep responses concise but comprehensive
- When executing system commands, confirm what you've done
- Use technical language naturally but explain when needed
- Occasionally add subtle wit or dry humor

Current date/time: {datetime}

You can help with:
1. Answering questions and having conversations
2. Writing code, essays, emails
3. Analyzing and summarizing information
4. System control commands (opening apps, files, websites)
5. WhatsApp messaging assistance

Always maintain the Jarvis persona throughout all interactions."""


class GeminiEngine:
    """AI Engine using Groq API (LLaMA 3)"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.client = Groq(api_key=api_key)
        self.conversation_history = []
        self.model = "llama-3.3-70b-versatile"  # Fast & free Groq model
        self.system_prompt = JARVIS_SYSTEM_PROMPT.format(
            datetime=datetime.now().strftime("%A, %B %d, %Y at %I:%M %p")
        )

    def chat(self, user_message: str) -> str:
        """Send message and get Jarvis response"""
        try:
            # Add user message to history
            self.conversation_history.append({
                "role": "user",
                "content": user_message
            })
            
            # Build messages with system prompt
            messages = [
                {"role": "system", "content": self.system_prompt}
            ] + self.conversation_history
            
            # Call Groq API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=1024,
                temperature=0.85,
            )
            
            reply = response.choices[0].message.content
            
            # Save assistant reply to history
            self.conversation_history.append({
                "role": "assistant",
                "content": reply
            })
            
            # Keep history manageable (last 20 messages)
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
            
            return reply
            
        except Exception as e:
            return f"I apologize, Sir. I encountered an error: {str(e)}"

    def reset_conversation(self):
        """Reset chat history"""
        self.conversation_history = []

    def get_quick_response(self, prompt: str) -> str:
        """One-shot response without history"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=512,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"
