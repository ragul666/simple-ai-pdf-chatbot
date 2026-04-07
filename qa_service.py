from typing import List
from langchain_groq import ChatGroq
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

class QAService:
    def __init__(self, api_key: str):
        self.api_key = api_key
        
        self.llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            groq_api_key=api_key,
            temperature=0.2
        )
        
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a helpful assistant that answers questions based on the provided document context. Only use information from the context to answer questions."),
            ("user", "Context:\n{context}\n\nQuestion: {question}\n\nAnswer:")
        ])
        
        self.chain = self.prompt | self.llm | StrOutputParser()

    def answer_question(self, documents: List[Document], question: str) -> str:
        if not documents:
            return "No document content available to answer your question."
        
        if len(documents) > 50:
            print(f"Warning: Processing {len(documents)} pages may take longer.")
        
        try:
            context = "\n\n".join([doc.page_content for doc in documents])
            
            response = self.chain.invoke({
                "context": context,
                "question": question
            })
            return response
        except Exception as e:
            raise RuntimeError(f"Failed to generate answer: {str(e)}")
