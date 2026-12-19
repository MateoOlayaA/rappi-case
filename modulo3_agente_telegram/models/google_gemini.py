# IMPORTACIONES
from langchain_google_genai import ChatGoogleGenerativeAI

class GoogleModelProvider:
    
    def __init__(self):
        pass
    
    def get_model(self, temperature: float, code_model: str):
        """
            Método que regresa el modelo LLM a usar
            del proveedor de Google.
        """
        try:
            
            llm = ChatGoogleGenerativeAI(
                model=code_model,
                #temperature=temperature,
            )
            
            return llm
            
        except Exception as e:
            raise ValueError(f"[ERROR] Problema al cargar modelo LLM: {str(e)}")
    
    def get_embedding(self, name_embedding: str):
        """
            Método que regresa el modelo embedding
            del proveedor de Google.
        """
        try:
            
            pass
            
        except Exception as e:
            raise ValueError(f"[ERROR] Problema al cargar embedding: {str(e)}")