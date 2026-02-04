import os 
import streamlit as st 
from langchain_groq import ChatGroq

class GroqLLM:
    def __init__(self, user_controls_input):
        self.user_controls_input=user_controls_input


    def get_llm_model(self):
        try: 
            groq_api_key = self.user_controls_input["GROQ_API_KEY"]
            selected_groq_model = self.user_controls_input["selected_groq_model"]

            if not groq_api_key:
                raise ValueError("GROQ API key is not provided")
            if not selected_groq_model:
                raise ValueError("GROQ Model is not selected")
                
            llm = ChatGroq(model_name=selected_groq_model, api_key=groq_api_key)
            
        except Exception as e:
            st.error(f"Error: {str(e)}")
            return None
        
        return llm
        