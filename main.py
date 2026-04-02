import requests
import os
from dotenv import load_dotenv
from pathlib import Path
import chromadb
from pypdf import PdfReader

# Load API key
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    print("❌ API key not found")
    exit()

print("✅ API key loaded")

# Initialize Chroma
client = chromadb.Client()
collection = client.create_collection(name="pdf_docs")


# 📄 LOAD PDF
def load_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text() + "\n"

    return text


# ✂️ SPLIT TEXT INTO CHUNKS
def chunk_text(text, chunk_size=150):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)

    return chunks


# 🤖 AI CALL
def call_ai(prompt):
    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "google/gemma-3-4b-it",
            "messages": [
                {"role": "system", "content": "Answer ONLY from given context."},
                {"role": "user", "content": prompt}
            ]
        }
    )

    result = response.json()
    return result["choices"][0]["message"]["content"]


# 🚀 MAIN
if __name__ == "__main__":
    pdf_path = input("\nEnter PDF path: ")

    # Step 1: Load PDF
    text = load_pdf(pdf_path)

    # Step 2: Chunk it
    chunks = chunk_text(text)

    print(f"✅ Created {len(chunks)} chunks")

    # Step 3: Store in ChromaDB
    for i, chunk in enumerate(chunks):
        collection.add(
            documents=[chunk],
            ids=[str(i)]
        )

    print("✅ PDF stored in ChromaDB")

    # Step 4: Query loop
    while True:
        user_query = input("\nAsk a question (or type 'exit'): ")

        if user_query.lower() == "exit":
            break

        results = collection.query(
            query_texts=[user_query],
            n_results=3
        )

        context = results["documents"][0]

        print("\n📚 Retrieved Context:")
        for c in context:
            print("-", c[:100], "...")

        prompt = f"""
Answer ONLY using the context below.
If answer is not present, say "I don't know".

Context:
{context}

Question:
{user_query}
"""

        answer = call_ai(prompt)

        print("\n🤖 Answer:")
        print(answer)