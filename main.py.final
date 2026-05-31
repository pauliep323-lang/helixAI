from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
from core.agents.observer import observer
from core.agents.fixer import fixer
from dotenv import load_dotenv
import os
from langchain_xai import ChatXAI
from langchain_core.messages import HumanMessage
from datetime import datetime

load_dotenv()

app = FastAPI(title="HelixAI")

app.mount("/static", StaticFiles(directory="static"), name="static")

llm = ChatXAI(
    model="grok-3",
    api_key=os.getenv("XAI_API_KEY"),
    temperature=0.7
)

companies = []

@app.get("/")
async def root():
    with open("static/index.html") as f:
        return HTMLResponse(f.read())

@app.get("/api/status")
async def status():
    scan_result = observer.scan()
    if scan_result["issues_detected"] > 0:
        fix_result = fixer.attempt_fix("Global system check")
        return {**scan_result, "fixer": fix_result}
    return scan_result

@app.post("/api/launch-company")
async def launch_company(data: dict):
    idea = data.get("idea", "")
    if not idea:
        return {"success": False, "message": "No idea provided"}

    prompt = f"Idea: {idea}\n\nCreate a company plan with name, description, tech stack, and next steps."

    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        ai_plan = response.content.strip()
        
        company = {
            "id": len(companies) + 1,
            "idea": idea,
            "full_plan": ai_plan,
            "status": "Active",
            "launched_at": datetime.now().strftime("%H:%M")
        }
        companies.append(company)
        
        return {"success": True, "company": company}
    except Exception as e:
        return {"success": False, "message": str(e)}

@app.get("/api/companies")
async def get_companies():
    return {"companies": companies}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
