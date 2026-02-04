from langgraph.graph import StateGraph, START, END
from src.langgraphagenticai.state.state import State
from src.langgraphagenticai.nodes.basic_chatbot_node import BasicChatbotNode 

class GraphBuilder: 

    def __init__(self, model):
        self.model = model 
        self.graph_builder = StateGraph(State)

    def basic_chatbot_build_graph(self):
        """ 
        Builds a basic chatbot graph using Langgraph. 
        This method will initialize a chatbot using the `BasicChatbotNode` class. 
        and integrates into the graph. The chatbot node is set as both the entry and exit point of the graph. 
        """ 
        self.basic_chatbot_node = BasicChatbotNode(self.model)
        self.graph_builder.add_node("chatbot", self.basic_chatbot_node.process)
        self.graph_builder.add_edge(START, "chatbot")
        self.graph_builder.add_edge("chatbot", END)
        return self.graph_builder

    def setup_graph(self, usecase):
        """ 
        Sets up the graph based on the selected use case. 
        This method will initialize a chatbot using the `BasicChatbotNode` class. 
        and integrates into the graph. The chatbot node is set as both the entry and exit point of the graph. 
        """ 
        if usecase == "Basic Chatbot":
            return self.basic_chatbot_build_graph().compile()
