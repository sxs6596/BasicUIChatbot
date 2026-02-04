from langgraph.graph import StateGraph, MessagesState, add_messages, START, END
from pydantic import BaseModel
from typing import List, Dict, Annotated, Sequence
from typing_extensions import TypedDict


class State(TypedDict):
    messages: Annotated[List, add_messages]