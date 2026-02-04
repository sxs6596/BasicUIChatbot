from src.langgraphagenticai.state.state import State
class BasicChatbotNode: 
    def __init__(self, llm):
        self.llm = llm
    
    def process(self, state:State):
        """ 
        Processes the state by adding messages to the state and generating a response using the LLM.
        """ 
        return {"messages": self.llm.invoke(state["messages"])}
    
