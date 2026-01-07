# from flask import Flask, render_template, request, jsonify
# from openai import OpenAI
# from dotenv import load_dotenv
# import os

# # ===============================
# # LOAD ENV VARIABLES (FIX #1)
# # ===============================
# load_dotenv()

# API_KEY = os.getenv("OPENAI_API_KEY")
# if not API_KEY:
#     raise RuntimeError("OPENAI_API_KEY not found in .env")

# # ===============================
# # APP SETUP
# # ===============================
# app = Flask(
#     __name__,
#     template_folder="views",
#     static_folder="static"
# )

# # Create OpenAI client AFTER env is loaded (FIX #2)
# client = OpenAI(api_key=API_KEY)

# # ===============================
# # IN-MEMORY CONVERSATION STORE
# # (simple, per-session demo)
# # ===============================
# conversation_history = [
#     {
#         "role": "system",
#         "content": (
#             "You are a senior AI developer assistant. "
#             "You explain concepts clearly, debug code methodically, "
#             "and provide production-quality advice."
#         )
#     }
# ]

# # ===============================
# # ROUTE: HOME
# # ===============================
# @app.route("/")
# def home():
#     return render_template("chatscreen.html")

# # ===============================
# # ROUTE: CHAT API
# # ===============================
# @app.route("/chat", methods=["POST"])
# def chat():
#     try:
#         data = request.get_json(force=True)
#         user_message = data.get("message", "").strip()

#         if not user_message:
#             return jsonify({"reply": "Please enter a valid message."})

#         print("📨 USER:", user_message)

#         # -------------------------------
#         # STORE USER MESSAGE (MEMORY)
#         # -------------------------------
#         conversation_history.append({
#             "role": "user",
#             "content": user_message
#         })

#         # -------------------------------
#         # SEND TO OPENAI
#         # -------------------------------
#         response = client.chat.completions.create(
#             model="gpt-4.1-mini",
#             messages=conversation_history,
#             temperature=0.6,  # controlled, senior-style responses
#             max_tokens=500
#         )

#         ai_reply = response.choices[0].message.content.strip()

#         print("🤖 AI:", ai_reply)

#         # -------------------------------
#         # STORE AI REPLY
#         # -------------------------------
#         conversation_history.append({
#             "role": "assistant",
#             "content": ai_reply
#         })

#         return jsonify({"reply": ai_reply})

#     except Exception as e:
#         print("❌ BACKEND ERROR:", repr(e))
#         return jsonify({
#             "error": "Backend error occurred. Check server logs."
#         }), 500

# # ===============================
# # RUN SERVER
# # ===============================
# if __name__ == "__main__":
#     app.run(debug=True)

# import os
# from openai import OpenAI
# from dotenv import load_dotenv
# from flask import Flask, render_template, request, jsonify
# import minimalCreator
# import minimalDebugger
# import minimalErrorAssistant

# # Load environment variables from .env
# load_dotenv()

# API_KEY = os.getenv("OPENAI_API_KEY")
# if not API_KEY:
#     raise RuntimeError("OPENAI_API_KEY not found in .env")

# # Create OpenAI client
# client = OpenAI(api_key=API_KEY)

# #assigning module as behaviors
# behavior1 = minimalCreator.system_prompt
# behavior2 = minimalDebugger.system_prompt
# behavior3 = minimalErrorAssistant.system_prompt


# assignBehavior = print("between 1 to 3 which behavior do you want to use")


# # Conversation memory
# # selection which system prompt to work with
# if assignBehavior == 1:
#     conversation_history = [
#         {
#             "role": "system",
#             "content": behavior1
#         }
#     ]
# elif assignBehavior == 2:
#     conversation_history = [
#         {
#             "role": "system",
#             "content": behavior2
#         }
#     ]
# if assignBehavior == 3:
#     conversation_history = [
#         {
#             "role": "system",
#             "content": behavior3
#         }
#     ]

# print("Mx.3 AI Assistant (Type 'exit' to quit)")

# while True:
#     user_input = input("You: ").strip()
    
#     if user_input.lower() == "exit":
#         print("Goodbye!")
#         break

#     if not user_input:
#         print("Please enter a valid message.")
#         continue

#     # Add user message to history
#     conversation_history.append({"role": "user", "content": user_input})

#     try:
#         # Send conversation to OpenAI
#         response = client.chat.completions.create(
#             model="gpt-4.1-mini",
#             messages=conversation_history,
#             temperature=0.6,
#             max_tokens=500
#         )

#         ai_reply = response.choices[0].message.content.strip()
#         print(f"AI: {ai_reply}")

#         # Store AI reply in history
#         conversation_history.append({"role": "assistant", "content": ai_reply})

#     except Exception as e:
#         print("Error:", e)

# app.py





# import os
# import time
# from dotenv import load_dotenv
# from openai import OpenAI
# from flask import Flask, render_template, request, jsonify, session

# import minimalCreator
# import minimalDebugger
# import minimalErrorAssistant

# load_dotenv()

# API_KEY = os.getenv("OPENAI_API_KEY")
# if not API_KEY:
#     raise RuntimeError("OPENAI_API_KEY not found in .env")

# VECTOR_STORE_ID = os.getenv("VECTOR_STORE_ID")
# if not VECTOR_STORE_ID:
#     raise RuntimeError("VECTOR_STORE_ID not found")

# client = OpenAI(api_key=API_KEY)

# # behaviors (system prompts)
# BEHAVIORS = {
#     1: minimalCreator.system_prompt,
#     2: minimalErrorAssistant.system_prompt,
#     3: minimalDebugger.system_prompt,
# }

# DEFAULT_BEHAVIOR = 1

# app = Flask(
#      __name__,
#     template_folder="views",     # <-- your HTML folder
#     static_folder="images",      # <-- your images folder
#     static_url_path="/images"
# )
# # required for session storage
# app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-change-me")


# def _init_conversation(behavior_id: int):
#     """Reset conversation with the selected system prompt."""
#     prompt = BEHAVIORS.get(behavior_id, BEHAVIORS[DEFAULT_BEHAVIOR])
#     session["behavior_id"] = behavior_id
#     session["conversation_history"] = [{"role": "system", "content": prompt}]


# def _get_history():
#     """Get or initialize session conversation."""
#     if "conversation_history" not in session:
#         _init_conversation(session.get("behavior_id", DEFAULT_BEHAVIOR))
#     return session["conversation_history"]


# def _trim_history(history, keep_last=20):
#     """Keep system msg + last N messages (user/assistant)."""
#     if not history:
#         return history
#     system_msg = history[0:1]
#     rest = history[1:]
#     rest = rest[-keep_last:]
#     return system_msg + rest


# @app.get("/")
# def index():
#     return render_template("chatscreen.html")


# @app.post("/chat")
# def chat():
#     data = request.get_json(silent=True) or {}
#     message = (data.get("message") or "").strip()
#     behavior_id = data.get("behavior")  # may be None

#     if not message:
#         return jsonify({"error": "Empty message"}), 400

#     # If frontend sends a behavior, switch/reset conversation to that behavior
#     if behavior_id is not None:
#         try:
#             behavior_id = int(behavior_id)
#         except ValueError:
#             return jsonify({"error": "Invalid behavior"}), 400
#         _init_conversation(behavior_id)

#     history = _get_history()
#     history.append({"role": "user", "content": message})

#     try:
#         response = client.chat.completions.create(
#             model="gpt-4.1-mini",
#             messages=history,
#             temperature=0.6,
#             max_tokens=500,
#         )
#         ai_reply = response.choices[0].message.content.strip()

#         history.append({"role": "assistant", "content": ai_reply})
#         session["conversation_history"] = _trim_history(history, keep_last=24)

#         return jsonify({"reply": ai_reply, "behavior": session.get("behavior_id", DEFAULT_BEHAVIOR)})

#     except Exception as e:
#         return jsonify({"error": str(e)}), 500


# @app.post("/reset")
# def reset():
#     """Optional: reset the chat (keeps current behavior)."""
#     current = session.get("behavior_id", DEFAULT_BEHAVIOR)
#     _init_conversation(current)
#     return jsonify({"ok": True, "behavior": current})


# if __name__ == "__main__":
#     app.run(debug=True)

import os
import re
from dotenv import load_dotenv
from openai import OpenAI
from flask import Flask, render_template, request, jsonify, session

from flask_session import Session  # NEW: server-side sessions

from lxml import etree  # pip install lxml

import minimalCreator
import minimalDebugger
import minimalErrorAssistant

# Load .env FIRST so any later imports (e.g., dbLoader) can read env vars safely
load_dotenv()

# Import DB module after env is loaded
import dbLoader


# -----------------------------
# Environment / Config
# -----------------------------
API_KEY = os.getenv("OPENAI_API_KEY")
if not API_KEY:
    raise RuntimeError("OPENAI_API_KEY not found in .env")

VECTOR_STORE_ID = os.getenv("VECTOR_STORE_ID")
if not VECTOR_STORE_ID:
    raise RuntimeError("VECTOR_STORE_ID not found in .env")

# Optional controls
RAG_ENABLED = os.getenv("RAG_ENABLED", "true").lower() in ("1", "true", "yes", "y")
RAG_TOP_K = int(os.getenv("RAG_TOP_K", "5"))

# IMPORTANT: keep retrieved context small or you'll get slow calls again
RAG_MAX_CHARS = int(os.getenv("RAG_MAX_CHARS", "12000"))

MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

# Prompt sizing controls (speed + context window protection)
KEEP_LAST_TURNS = int(os.getenv("KEEP_LAST_TURNS", "16"))  # user+assistant messages (not counting system)
MAX_MSG_CHARS_FOR_MODEL = int(os.getenv("MAX_MSG_CHARS_FOR_MODEL", "12000"))
MAX_TOTAL_CHARS_FOR_MODEL = int(os.getenv("MAX_TOTAL_CHARS_FOR_MODEL", "30000"))

client = OpenAI(api_key=API_KEY)

# behaviors (system prompts)
BEHAVIORS = {
    1: minimalCreator.system_prompt,        # Module 1: Minimal XML Creator
    2: minimalErrorAssistant.system_prompt, # Module 2: Error Assistant
    3: minimalDebugger.system_prompt,       # Module 3: Debugger
}
DEFAULT_BEHAVIOR = 1


# -----------------------------
# Flask App Setup
# -----------------------------
app = Flask(
    __name__,
    template_folder="views",
    static_folder="images",
    static_url_path="/images",
)

app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-change-me")

# NEW: server-side session storage (fixes "cookie too large")
app.config["SESSION_TYPE"] = os.getenv("SESSION_TYPE", "filesystem")
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_USE_SIGNER"] = True
Session(app)


# -----------------------------
# Formatting Enforcement Helpers
# -----------------------------
XML_BLOCK_RE = re.compile(r"```xml\s*(.*?)\s*```", re.DOTALL | re.IGNORECASE)

def _pretty_xml(xml_text: str) -> str:
    try:
        parser = etree.XMLParser(remove_blank_text=True, recover=True)
        root = etree.fromstring(xml_text.encode("utf-8"), parser=parser)
        pretty = etree.tostring(root, pretty_print=True, encoding="unicode")
        return pretty.strip()
    except Exception:
        return xml_text.strip()

def _extract_xml_block(text: str):
    m = XML_BLOCK_RE.search(text or "")
    if not m:
        return None
    return m.group(1).strip()

def _enforce_module1_xml_only(ai_text: str) -> str:
    inner = _extract_xml_block(ai_text)
    if inner is None:
        return (ai_text or "").strip()
    formatted = _pretty_xml(inner)
    return f"```xml\n{formatted}\n```"

def _normalize_numbered_steps(text: str) -> str:
    return re.sub(r"(?<!\n)\s+(\d+\))", r"\n\n\1", (text or "").strip())


# -----------------------------
# NEW: Prompt compaction helpers (speed / context protection)
# -----------------------------
def _compact_text(text: str, max_chars: int = 12000) -> str:
    """
    Keep only a bounded amount of text for the model prompt.
    Full text is still stored in DB (you already do insert_message()).
    """
    text = (text or "").strip()
    if len(text) <= max_chars:
        return text

    head = int(max_chars * 0.7)
    tail = max_chars - head
    return (
        text[:head]
        + "\n\n[...TRUNCATED FOR SPEED / CONTEXT WINDOW...]\n\n"
        + text[-tail:]
    )

def _build_model_messages_from_history(history):
    """
    1) Keep system message
    2) Keep last N turns
    3) Compact each message
    4) Enforce a max total char budget for the call
    """
    if not history:
        return []

    system_msg = history[0:1]
    rest = history[1:]

    # Keep only last N messages (turns)
    rest = rest[-KEEP_LAST_TURNS:]

    # Compact individual messages
    compacted = []
    for m in (system_msg + rest):
        role = m.get("role")
        content = _compact_text(m.get("content", ""), MAX_MSG_CHARS_FOR_MODEL)
        compacted.append({"role": role, "content": content})

    # Enforce total budget (drop oldest non-system until under limit)
    def total_chars(msgs):
        return sum(len(x.get("content", "")) for x in msgs)

    while len(compacted) > 1 and total_chars(compacted) > MAX_TOTAL_CHARS_FOR_MODEL:
        # drop the oldest non-system message
        compacted.pop(1)

    return compacted


# -----------------------------
# Conversation Helpers
# -----------------------------
def _init_conversation(behavior_id: int):
    """Reset conversation with the selected system prompt."""
    prompt = BEHAVIORS.get(behavior_id, BEHAVIORS[DEFAULT_BEHAVIOR])
    session["behavior_id"] = behavior_id

    # Store only a *bounded* history; full content remains in DB anyway.
    session["conversation_history"] = [{"role": "system", "content": prompt}]

def _get_history():
    if "conversation_history" not in session:
        _init_conversation(session.get("behavior_id", DEFAULT_BEHAVIOR))
    return session["conversation_history"]


# -----------------------------
# DB Session Helpers
# -----------------------------
def _get_or_create_db_session_id() -> str:
    if session.get("db_session_id"):
        return session["db_session_id"]

    behavior_id = session.get("behavior_id", DEFAULT_BEHAVIOR)
    sid = dbLoader.create_chat_session(behavior_id)
    session["db_session_id"] = str(sid)
    return session["db_session_id"]


# -----------------------------
# RAG Retrieval
# -----------------------------
def _retrieve_context_from_vector_store(query: str, top_k: int = 5, max_chars: int = 6000) -> str:
    if not RAG_ENABLED:
        return ""

    query = (query or "").strip()
    if not query:
        return ""

    try:
        results = client.vector_stores.search(
            vector_store_id=VECTOR_STORE_ID,
            query=query,
        )
    except Exception:
        return ""

    contexts = []
    for item in (results.data or [])[:top_k]:
        content = getattr(item, "content", None)
        if not content:
            continue

        for part in content:
            if getattr(part, "type", None) == "text":
                text = getattr(part, "text", None)
                if text:
                    contexts.append(text.strip())

    context_text = "\n\n---\n\n".join([c for c in contexts if c])

    if max_chars and len(context_text) > max_chars:
        context_text = context_text[:max_chars] + "\n\n[TRUNCATED]"
    return context_text


# -----------------------------
# Routes
# -----------------------------
@app.get("/")
def index():
    return render_template("chatscreen.html")


@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message_full = (data.get("message") or "").strip()
    behavior_id = data.get("behavior")  # may be None

    if not message_full:
        return jsonify({"error": "Empty message"}), 400

    # If frontend sends a behavior, switch/reset conversation to that behavior
    if behavior_id is not None:
        try:
            behavior_id = int(behavior_id)
        except ValueError:
            return jsonify({"error": "Invalid behavior"}), 400

        _init_conversation(behavior_id)

        # Start a fresh DB session when switching behavior
        try:
            sid = dbLoader.create_chat_session(behavior_id)
            session["db_session_id"] = str(sid)
        except Exception:
            session.pop("db_session_id", None)

    history = _get_history()

    # Ensure DB session exists (non-fatal if DB is down)
    db_session_id = None
    try:
        db_session_id = _get_or_create_db_session_id()
    except Exception:
        db_session_id = None

    # Persist FULL user message to DB (so you don't lose the 1000+ lines)
    if db_session_id:
        try:
            dbLoader.insert_message(db_session_id, "user", message_full)
            dbLoader.touch_chat_session(db_session_id)
        except Exception:
            pass

    # But only keep a compacted version in history/prompt (speed)
    message_for_prompt = _compact_text(message_full, MAX_MSG_CHARS_FOR_MODEL)
    history.append({"role": "user", "content": message_for_prompt})

    # RAG retrieval (based on latest user message, use full message for better query)
    context_text = _retrieve_context_from_vector_store(
        query=message_full,
        top_k=RAG_TOP_K,
        max_chars=RAG_MAX_CHARS,
    )

    if db_session_id and context_text:
        try:
            dbLoader.insert_rag_retrieval(
                session_id=db_session_id,
                query=message_full,
                top_k=RAG_TOP_K,
                context_text=context_text,
            )
        except Exception:
            pass

    # Build bounded model prompt
    call_messages = _build_model_messages_from_history(history)

    if context_text:
        rag_system = (
            "You have access to retrieved reference context.\n"
            "Rules:\n"
            "1) Use the context to answer when relevant.\n"
            "2) If the answer is not in the context and not inferable, say you don't know.\n"
            "3) Do not invent details not present in the context.\n\n"
            f"Retrieved context:\n{context_text}"
        )
        call_messages.insert(1, {"role": "system", "content": rag_system})

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=call_messages,
            temperature=0.2,
            max_tokens=500,
        )

        ai_reply_full = (response.choices[0].message.content or "").strip()

        active_behavior = session.get("behavior_id", DEFAULT_BEHAVIOR)
        if active_behavior == 1:
            ai_reply_full = _enforce_module1_xml_only(ai_reply_full)
        else:
            ai_reply_full = _normalize_numbered_steps(ai_reply_full)

        # Persist assistant FULL reply to DB
        if db_session_id:
            try:
                dbLoader.insert_message(db_session_id, "assistant", ai_reply_full)
                dbLoader.touch_chat_session(db_session_id)
            except Exception:
                pass

        # Keep compact assistant reply in session history (speed + bounded growth)
        ai_reply_for_prompt = _compact_text(ai_reply_full, MAX_MSG_CHARS_FOR_MODEL)
        history.append({"role": "assistant", "content": ai_reply_for_prompt})

        # Keep history bounded in session
        # (system + last KEEP_LAST_TURNS messages)
        system_msg = history[0:1]
        rest = history[1:][-KEEP_LAST_TURNS:]
        session["conversation_history"] = system_msg + rest

        return jsonify({
            "reply": ai_reply_full,  # return full reply to UI
            "behavior": session.get("behavior_id", DEFAULT_BEHAVIOR),
            "rag_used": bool(context_text),
            "db_session_id": db_session_id,
        })

    except Exception as e:
        # Consider app.logger.exception(e) in real debugging
        return jsonify({"error": str(e)}), 500


@app.post("/reset")
def reset():
    current = session.get("behavior_id", DEFAULT_BEHAVIOR)
    _init_conversation(current)

    try:
        sid = dbLoader.create_chat_session(current)
        session["db_session_id"] = str(sid)
    except Exception:
        session.pop("db_session_id", None)

    return jsonify({"ok": True, "behavior": current})


if __name__ == "__main__":
    # IMPORTANT: avoids double-start issues when you have background workers
    app.run(debug=True, use_reloader=False)