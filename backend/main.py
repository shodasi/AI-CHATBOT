import os
import uuid
import sqlite3
from datetime import datetime
from typing import Optional, List

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

# --- Optional: OpenAI (if you already use it) -------------------------------
OPENAI_AVAILABLE = False
try:
    from openai import OpenAI
    from dotenv import load_dotenv
    load_dotenv()
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY".lower())
    if OPENAI_API_KEY:
        client = OpenAI(api_key=OPENAI_API_KEY)
        OPENAI_AVAILABLE = True
except Exception:
    OPENAI_AVAILABLE = False
# ---------------------------------------------------------------------------

app = FastAPI(title="AI Chatbot API", version="1.0.0")

# ---------- Models ----------
class ChatMessage(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    session_id: str
    conversation_id: str

# ---------- DB Helpers ----------
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # one level up from backend/
DB_PATH = os.path.join(BASE_DIR, "chatbot.db")

def ensure_db():
    os.makedirs(BASE_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS conversations (
            id TEXT PRIMARY KEY,
            session_id TEXT NOT NULL,
            user_message TEXT NOT NULL,
            ai_response TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()
    conn.close()

ensure_db()

# ---------- Special-case answers you requested ----------
def get_special_answer(user_text: str) -> Optional[str]:
    """
    Returns a deterministic answer for:
      1) Food recipes related Qs
      2) Today's date/time/year
      3) Mahabharat topic
    If not matched, returns None.
    """
    msg = user_text.lower()

    # 1) Food / Recipe triggers
    recipe_triggers = ["recipe", "cook", "cooking", "food", "how to make", "prepare", "ingredients"]
    if any(t in msg for t in recipe_triggers):
        # Neat, short recipe (screenshot-friendly)
        return (
            "Paneer Butter Masala – Quick Recipe\n"
            "Ingredients:\n"
            "• Paneer 200 g • Butter 2 tbsp • Oil 1 tbsp • Onions 2 • Tomatoes 3\n"
            "• Cashews 10 • Ginger-garlic paste 1 tsp • Chili pwdr 1 tsp • Garam masala ½ tsp\n"
            "• Turmeric ¼ tsp • Salt • Cream 2 tbsp • Kasuri methi (optional)\n\n"
            "Steps:\n"
            "1) Sauté onions, tomatoes & cashews; blend to a smooth paste.\n"
            "2) In butter+oil, add paste, chili, turmeric, garam masala, salt; cook 3–4 min.\n"
            "3) Add paneer cubes + little water; simmer 4–5 min.\n"
            "4) Finish with cream & crushed kasuri methi. Serve hot with naan/roti."
        )

    # 2) Date / Time / Year triggers
    time_triggers = ["date", "time", "year", "today", "current time", "today date"]
    if any(t in msg for t in time_triggers):
        now = datetime.now()
        # e.g., "21 August 2025, 06:45 AM (IST)"
        human_date = now.strftime("%d %B %Y")
        human_time = now.strftime("%I:%M %p")
        return f"Today is {human_date}, and the current time is {human_time}."

    # 3) Mahabharat triggers
    if "mahabharat" in msg or "maha bharat" in msg or "mahabharata" in msg:
        return (
            "Mahabharat is an ancient Indian epic attributed to Vyasa. "
            "It narrates the conflict between the Pandavas and Kauravas, explores dharma (righteous duty), "
            "and includes the Bhagavad Gita—Krishna’s discourse to Arjuna—on ethics, action, and devotion."
        )

    return None

# ---------- Friendly fallback used when OpenAI is unavailable/errors ----------
def get_contextual_fallback_response(user_text: str, history: Optional[List[str]] = None) -> str:
    special = get_special_answer(user_text)
    if special:
        return special

    # Generic friendly fallback
    return (
        "I can help with food recipes, today's date & time, or Mahabharat. "
        "Please ask one of these!"
    )

# ---------- Core AI response (wraps specials + OpenAI + fallbacks) ----------
async def get_ai_response(user_message: str, conversation_history: Optional[List[str]] = None) -> str:
    """
    1) First, check your requested special cases and return immediately if matched.
    2) Else, try OpenAI (if configured).
    3) Else, return friendly fallback.
    """
    # Step 1: Your requested special-cases
    special = get_special_answer(user_message)
    if special:
        return special

    # Step 2: Try OpenAI if available
    if OPENAI_AVAILABLE:
        try:
            # You can change model if needed
            completion = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful, concise assistant."},
                    {"role": "user", "content": user_message},
                ],
                temperature=0.4,
            )
            return completion.choices[0].message.content.strip()
        except Exception as api_error:
            # If OpenAI fails, provide intelligent fallback responses
            return get_contextual_fallback_response(user_message, conversation_history)
    else:
        # Use demo mode with intelligent responses
        return get_contextual_fallback_response(user_message, conversation_history)

# ===================== API ENDPOINTS (your existing paths) =====================

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(chat_message: ChatMessage):
    try:
        # Generate session ID if not provided
        session_id = chat_message.session_id or str(uuid.uuid4())
        conversation_id = str(uuid.uuid4())

        # Get AI response (now includes your special-case logic)
        ai_response = await get_ai_response(chat_message.message)

        # Save to database
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO conversations (id, session_id, user_message, ai_response)
            VALUES (?, ?, ?, ?)
            """,
            (conversation_id, session_id, chat_message.message, ai_response),
        )
        conn.commit()
        conn.close()

        return ChatResponse(
            response=ai_response,
            session_id=session_id,
            conversation_id=conversation_id,
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/conversations/{session_id}")
async def get_conversation_history(session_id: str):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT user_message, ai_response, timestamp
            FROM conversations
            WHERE session_id = ?
            ORDER BY timestamp ASC
            """,
            (session_id,),
        )
        conversations = [
            {
                "user_message": row[0],
                "ai_response": row[1],
                "timestamp": row[2],
            }
            for row in cursor.fetchall()
        ]
        conn.close()
        return {"conversations": conversations}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/conversations/{session_id}")
async def clear_conversation_history(session_id: str):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM conversations WHERE session_id = ?", (session_id,))
        conn.commit()
        conn.close()
        return {"message": "Conversation history cleared successfully"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Serve the main page (your existing root)
@app.get("/")
async def read_root():
    frontend_path = os.path.join(BASE_DIR, "frontend", "index.html")
    return FileResponse(frontend_path)

if __name__ == "__main__":
    import uvicorn
    # Run on all interfaces so you can access from browser easily
    uvicorn.run(app, host="0.0.0.0", port=8000)
