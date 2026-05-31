from langchain_xai import ChatXAI
from langchain_core.messages import HumanMessage
import os
from dotenv import load_dotenv

load_dotenv()

class FixerAgent:
    """Real AI Fixer - Uses Grok to think of actual fixes."""
    
    def __init__(self):
        self.fixes_applied = 0
        self.llm = ChatXAI(
            model="grok-3",           # or grok-2-1212 if grok-3 not available
            api_key=os.getenv("XAI_API_KEY"),
            temperature=0.6
        )
    
    def attempt_fix(self, issue_description):
        self.fixes_applied += 1
        
        prompt = f"""
You are a world-class senior software engineer working on HelixAI - 
a self-healing autonomous company platform.

Detected Issue: {issue_description}

Give a clear, practical, and helpful fix or suggestion.
Keep it concise but actionable.
        """
        
        try:
            response = self.llm.invoke([HumanMessage(content=prompt)])
            fix_text = response.content.strip()
            
            return {
                "success": True,
                "fix_description": fix_text,
                "fixes_applied": self.fixes_applied,
                "message": "✅ Grok AI analyzed the issue and suggested a real fix."
            }
        except Exception as e:
            return {
                "success": False,
                "fix_description": "Failed to get AI response.",
                "fixes_applied": self.fixes_applied,
                "message": str(e)
            }

# Create instance
fixer = FixerAgent()
