# mx3-ai-Assistant
a full stack ai intergrate application, that helps MX 3 users resolve issues on the transformer task in the mx 3 application

# High-Level Overview Documentation — Murex Minimaliser Assistant (Flask + OpenAI + Vector Store + Postgres)
# 1) Purpose
This application is a Flask-based chat assistant designed to help users work with MxML minimals and related operational troubleshooting. It combines:

# LLM responses (OpenAI)
# RAG retrieval from an OpenAI Vector Store (PDF knowledge base indexed for search)
Session-based chat UI
PostgreSQL persistence for chat history and RAG retrieval traces
The goal is to provide interactive guidance and/or produce outputs (e.g., minimal XML) based on system prompts and retrieved documentation.

# 2) Core Components
# 2.1 Flask Backend (app.py)
The Flask server provides:

A web page endpoint for the chat UI.
A /chat endpoint to process user messages.
A /reset endpoint to reset the conversation state.
It maintains per-user state using Flask’s cookie-based session.

# 2.2 Behavior Modules (System Prompts)
The application supports multiple “modes” (behaviors). Each behavior corresponds to a different system prompt:

# Module 1: Minimal XML Creator (Template-driven minimalisation)
# Module 2: Error Assistant (RAG grounded error interpretation)
# Module 3: Debugger / additional helper behavior
# These prompts are imported from:

minimalCreator
minimalErrorAssistant
minimalDebugger
The selected behavior determines how the assistant responds.

# 2.3 OpenAI Client (LLM)
The app calls OpenAI to produce responses:

It uses client.chat.completions.create(...) with:
model from env (default gpt-4.1-mini)
conversation history as messages
The model response is appended back into the session conversation history.

# 2.4 OpenAI Vector Store (RAG Retrieval)
Because direct “tool_resources” retrieval was not available in your environment for Responses, you implemented classic 2-step RAG:

Retrieve relevant chunks from the Vector Store using:

client.vector_stores.search(vector_store_id=..., query=...)
Inject retrieved text into the LLM call as an additional system message (a “Retrieved context” block).

This makes responses grounded in your indexed PDF content.

# RAG behavior is controlled by env vars:

# RAG_ENABLED
RAG_TOP_K
RAG_MAX_CHARS
# 2.5 PostgreSQL Persistence (dbLoader.py)
The app writes runtime data to Postgres using a small DB access layer (your dbLoader module). It stores:

# chat_sessions

one row per conversation thread (per browser session, per reset, and/or per behavior switch depending on your final logic)
chat_messages

all user and assistant messages saved with role and timestamp
rag_retrievals

for each message where retrieval was used, the query and retrieved context are stored
This allows auditability, debugging, analytics, and later replays.

# 3) Runtime Flow (End-to-End)
# 3.1 Initial Page Load
User hits /
Flask serves chatscreen.html
No DB writes necessarily happen here.

# 3.2 Chat Request (POST /chat)
When the user sends a chat message:

Input validation

Reject empty messages.
Behavior selection

If the frontend sends a behavior id:
The conversation is reset to that system prompt.
(Optionally) a new DB chat_sessions row is created to separate logs by behavior.
Conversation history update

The user message is appended to session["conversation_history"].
DB persistence: user message

The app ensures a chat_sessions.id exists for the user’s browser session.
Inserts a row into chat_messages with role=user.
RAG retrieval (optional)

If enabled, query the vector store using the user message.
Build context_text from the top results and cap to RAG_MAX_CHARS.
If context_text exists:
Persist it into rag_retrievals.
Inject it into the LLM prompt as a system message.
LLM call

Uses chat.completions with:
behavior system prompt
retrieved context system prompt (when used)
prior messages from session history
DB persistence: assistant reply

Insert assistant response into chat_messages with role=assistant.
Return JSON

reply
selected behavior
rag_used boolean
# 3.3 Reset (POST /reset)
Resets the conversation history to the current behavior’s system prompt.
Optionally creates a new chat_sessions row (to cleanly segment the new conversation).
# 4) Data Model (Postgres Tables)
# 4.1 chat_sessions
Stores one conversation thread.

Typical columns:

id (UUID)
behavior_id (int)
created_at, updated_at
# 4.2 chat_messages
Stores all messages.

Typical columns:

id (bigserial)
session_id (uuid FK)
role (system/user/assistant)
content
created_at
# 4.3 rag_retrievals
Stores retrieval traces.

Typical columns:

id (bigserial)
session_id (uuid FK nullable)
query
top_k
context_text
created_at
# 5) Configuration (Environment Variables)
Minimum required:

OPENAI_API_KEY
VECTOR_STORE_ID
DATABASE_URL
FLASK_SECRET_KEY
Optional:

RAG_ENABLED (default true)
RAG_TOP_K (default 5)
RAG_MAX_CHARS (default 6000)
OPENAI_MODEL (default gpt-4.1-mini)
# 6) Key Design Choices / Notes
Session-based memory: conversation is stored in Flask cookie session, trimmed to a recent window.
RAG injection: retrieved text is not persisted into the chat history (only into DB logs) to avoid bloating tokens.
Fail-open retrieval: if vector retrieval fails, the chat still works (just without RAG context).
DB safety: DB write failures shouldn’t block core chat flow (depending on your try/except choices).
# 7) Next Logical Enhancements (Optional)
Add user identity/auth and map sessions to users.
Add a /history/<session_id> endpoint to view stored chat logs.
Add structured RAG citations (store chunk metadata + page references if available).
Add migrations (Alembic/Flask-Migrate) instead of one-off schema creation scripts.
Move session storage server-side (Redis) if you want reliable multi-instance deployments.
If you want, paste your final dbLoader.py and I’ll align this documentation to the exact function names and any additional fields you included.
