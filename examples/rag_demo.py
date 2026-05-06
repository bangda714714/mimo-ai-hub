"""
RAG (Retrieval-Augmented Generation) Demo
=========================================

Demonstrates how to build a simple RAG system using
MiMo reasoning model for document Q&A.

This showcases advanced usage: embedding-based retrieval
combined with MiMo's powerful reasoning capabilities.

Usage:
    export MIMO_API_KEY="your-api-key"
    python examples/rag_demo.py
"""

from src import MiMoClient
from src.modules.chat import Conversation


class SimpleRAG:
    """
    A simple RAG system using MiMo for document Q&A.
    
    In production, replace the mock retrieval with a proper
    vector database (e.g., Milvus, Chroma, or Qdrant).
    """

    def __init__(self, client: MiMoClient):
        self.client = client
        self.documents = {}
        self.conversation = Conversation(
            system_prompt=(
                "You are a document analysis assistant. Answer questions "
                "based ONLY on the provided context. If the context doesn't "
                "contain the answer, say so clearly."
            )
        )

    def add_document(self, doc_id: str, content: str) -> None:
        """Add a document to the knowledge base."""
        self.documents[doc_id] = content
        print(f"Document added: {doc_id} ({len(content)} chars)")

    def retrieve(self, query: str, top_k: int = 2) -> list[str]:
        """
        Retrieve relevant document chunks for a query.
        
        This is a mock implementation. Replace with proper
        embedding similarity search in production.
        """
        # Simple keyword matching as placeholder
        query_keywords = set(query.lower().split())
        scored_docs = []

        for doc_id, content in self.documents.items():
            content_lower = content.lower()
            score = sum(1 for kw in query_keywords if kw in content_lower)
            if score > 0:
                scored_docs.append((score, content))

        scored_docs.sort(reverse=True)
        return [content for _, content in scored_docs[:top_k]]

    def query(self, question: str) -> str:
        """Ask a question about the indexed documents."""
        # Retrieve relevant context
        contexts = self.retrieve(question)
        if not contexts:
            return "No relevant documents found for your question."

        # Build prompt with context
        context_text = "\n\n---\n\n".join(contexts)
        prompt = (
            f"Context:\n{context_text}\n\n"
            f"Question: {question}\n\n"
            f"Answer based on the context above:"
        )

        self.conversation.clear()
        self.conversation.add_user_message(prompt)
        response = self.client.chat.complete(
            messages=self.conversation.messages,
            model="mimo-v2.5-reasoning",
        )
        return response.text


def main():
    client = MiMoClient()
    rag = SimpleRAG(client)

    # Index some sample documents
    rag.add_document("doc1", """
    Xiaomi MiMo is Xiaomi's proprietary large language model.
    The V2.5 series includes reasoning, multimodal (vision),
    and voice synthesis/recognition capabilities.
    The API is available through platform.xiaomimimo.com.
    """)

    rag.add_document("doc2", """
    The MiMo Orbit incentive program offers up to
    100 trillion tokens for free to qualified developers.
    The program runs from April 28 to May 28, 2026.
    """)

    # Ask questions
    questions = [
        "What is MiMo and what can it do?",
        "Tell me about the token incentive program.",
        "How do I access the MiMo API?",
    ]

    for question in questions:
        print(f"\n{'='*60}")
        print(f"Q: {question}")
        answer = rag.query(question)
        print(f"A: {answer}")

    client.close()


if __name__ == "__main__":
    main()
