from datetime import datetime

class ObserverAgent:
    """The eyes and ears of Helix - watches for issues in AI apps"""
    
    def __init__(self):
        self.start_time = datetime.now()
        self.issues_found = 0
    
    def scan(self):
        """Simulate scanning the codebase"""
        self.issues_found += 1 if self.issues_found < 3 else 0
        return {
            "status": "scanning",
            "uptime": str(datetime.now() - self.start_time).split('.')[0],
            "issues_detected": self.issues_found,
            "message": "Monitoring FastAPI + LangChain app for bugs, slow queries, and outdated models..."
        }

observer = ObserverAgent()
