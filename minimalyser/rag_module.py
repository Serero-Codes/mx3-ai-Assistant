# import os
# from dotenv import load_dotenv

# # LangChain components
# from langchain_openai import OpenAIEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain.docstore.document import Document
# from langchain.chains import RetrievalQA
# from langchain.chat_models import ChatOpenAI

# # PDF reader
# from PyPDF2 import PdfReader


# # ===============================
# # ENVIRONMENT SETUP
# # ===============================

# # Load variables from .env file
# # This allows us to keep the API key OUT of the code
# load_dotenv()

# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# # Stop execution early if API key is missing
# if not OPENAI_API_KEY:
#     raise RuntimeError(
#         "OPENAI_API_KEY not found. "
#         "Make sure you created a .env file with your key."
#     )


# # ===============================
# # PDF LOADING
# # ===============================

# def load_pdf_text(pdf_path: str) -> str:
#     """
#     Reads a PDF file and extracts all text.

#     Args:
#         pdf_path (str): Path to the PDF file

#     Returns:
#         str: Full text extracted from the PDF
#     """
#     reader = PdfReader(pdf_path)
#     full_text = ""

#     for page in reader.pages:
#         # Extract text from each page
#         page_text = page.extract_text()
#         if page_text:
#             full_text += page_text + "\n"

#     return full_text


# # ===============================
# # TEXT SPLITTING
# # ===============================

# def split_text_into_chunks(text: str):
#     """
#     Splits large text into smaller overlapping chunks.

#     Why?
#     - LLMs cannot process very large text at once
#     - Smaller chunks improve search accuracy

#     Returns:
#         List[str]: List of text chunks
#     """
#     splitter = RecursiveCharacterTextSplitter(
#         chunk_size=1000,      # max characters per chunk
#         chunk_overlap=150     # overlap helps preserve context
#     )

#     return splitter.split_text(text)


# # ===============================
# # VECTOR STORE CREATION
# # ===============================

# def build_vector_store(chunks):
#     """
#     Converts text chunks into embeddings
#     and stores them in a FAISS vector database.

#     Returns:
#         FAISS: Vector store object
#     """
#     # Create embedding model
#     embeddings = OpenAIEmbeddings()

#     # Convert text chunks into LangChain Documents
#     documents = [Document(page_content=chunk) for chunk in chunks]

#     # Build FAISS vector store
#     vector_store = FAISS.from_documents(documents, embeddings)

#     return vector_store


# # ===============================
# # QA CHAIN CREATION
# # ===============================

# def create_qa_chain(vector_store):
#     """
#     Creates a Retrieval-QA chain.

#     Flow:
#     User question →
#     Relevant chunks retrieved from FAISS →
#     Sent to LLM →
#     Final answer returned
#     """

#     llm = ChatOpenAI(
#         model_name="gpt-4.1-mini",
#         temperature=0.2, 
#         openai_api_key=OPENAI_API_KEY
#     )

#     qa_chain = RetrievalQA.from_chain_type(
#         llm=llm,
#         retriever=vector_store.as_retriever(),
#         return_source_documents=False
#     )

#     return qa_chain

# # MAIN (TERMINAL TEST)

# if __name__ == "__main__":

#     print("📄 Loading PDF...")
#     pdf_text = load_pdf_text("example.pdf")

#     print("✂️ Splitting text into chunks...")
#     chunks = split_text_into_chunks(pdf_text)

#     print("🧠 Creating vector database...")
#     vector_store = build_vector_store(chunks)

#     print("🤖 Initializing AI assistant...")
#     qa = create_qa_chain(vector_store)

#     print("\n✅ RAG system is ready!")
#     print("Ask questions about the PDF (type 'exit' to quit)\n")

#     while True:
#         user_question = input("You: ").strip()

#         if user_question.lower() == "exit":
#             print("👋 Exiting...")
#             break

#         # Run question through RAG pipeline
#         answer = qa.run(user_question)

#         print("AI:", answer)

#UczsMoR7sAKVXSU1SoEPhq


#vs_6944355bca008191a5bfaddf50c50a9a
import os
import time
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
if not API_KEY:
    raise RuntimeError("OPENAI_API_KEY not found in .env")

VECTOR_STORE_ID = os.getenv("VECTOR_STORE_ID")
if not VECTOR_STORE_ID:
    raise RuntimeError("VECTOR_STORE_ID not found")

client = OpenAI(api_key=API_KEY)

question = "What are the minimal mandatory nodes for insertion?"

results = client.vector_stores.search(
    vector_store_id=VECTOR_STORE_ID,
    query=question,
)

# Build context from top hits
contexts = []
for item in results.data[:5]:
    # each item typically has `content` with text segments
    # keep it defensive because shapes can vary by SDK revision
    if hasattr(item, "content") and item.content:
        for c in item.content:
            if getattr(c, "type", None) == "text":
                contexts.append(c.text)

context_text = "\n\n---\n\n".join(contexts)

print("Retrieved chars:", len(context_text))

resp = client.responses.create(
    model="gpt-4.1-mini",
    input=[
        {
            "role": "system",
            "content": "Answer using ONLY the provided context. If missing, say you don't know."
        },
        {
            "role": "user",
            "content": f"Question: {question}\n\nContext:\n{context_text}"
        }
    ]
)

print(resp.output_text)