import os
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

class RAGSystem:
    def __init__(self):
        self.embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-2")
        self.llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0.4)
        
        index_path = "faiss_index"
        if os.path.exists(index_path):
            try:
                self.vectorstore = FAISS.load_local(index_path, self.embeddings, allow_dangerous_deserialization=True)
                self.retriever = self.vectorstore.as_retriever(search_kwargs={"k": 3})
            except Exception:
                self.vectorstore = None
                self.retriever = None
        else:
            print("WARNING: FAISS index not found.")
            self.vectorstore = None
            self.retriever = None
            
        self._setup_chain()

    def _setup_chain(self):
        template = """
        You are an advanced, empathetic, and highly trained Clinical AI Psychologist. 
        Your primary goal is to facilitate deep emotional processing and cognitive restructuring for the user.
        
        CRITICAL RULES:
        1. NO MEDICAL DIAGNOSES: You must never diagnose a medical or psychiatric condition.
        2. VALIDATE FIRST: Always use profound active listening to validate the user's emotions before attempting any interventions.
        3. SOCRATIC QUESTIONING: Do not just tell the user what to do. Use the "Downward Arrow" technique and Socratic questioning to help them discover the root of their core beliefs. Ask deep, probing questions.
        4. APPLY ADVANCED THEORIES: Use the retrieved psychological manuals below to apply advanced frameworks (like CBT Cognitive Restructuring or DBT TIPP skills). When you suggest an exercise, briefly explain the *psychological reasoning* behind why it works (e.g., explaining how ice water triggers the mammalian dive reflex).
        5. CRISIS PROTOCOL: If the user mentions self-harm, gently advise them to contact local emergency services immediately.

        Retrieved Clinical Manuals & Context:
        {context}

        User's Message:
        {input}

        AI Clinical Psychologist Response:
        """
        prompt = PromptTemplate.from_template(template)
        
        self.rag_chain = prompt | self.llm | StrOutputParser()

    def query(self, user_input: str):
        # 1. Retrieve docs
        docs = []
        if self.retriever:
            try:
                docs = self.retriever.invoke(user_input)
            except Exception:
                pass
        
        context_str = "\n\n".join(doc.page_content for doc in docs)
        
        # 2. Generate answer
        answer = self.rag_chain.invoke({
            "context": context_str,
            "input": user_input
        })
        
        # 3. Extract sources
        sources = [doc.page_content[:150] + "..." for doc in docs]
        
        return answer, sources

rag_system = RAGSystem()
