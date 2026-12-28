from typing import TypedDict
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    name: str
    age: str
    final: str

def first_node(state: AgentState) -> AgentState:
    """This is the first node in the sequence"""
    state["final"] = f"Hi {state["name"]}"
    return state

def second_node(state: AgentState) ->AgentState:
    """This is the second node in the sequence"""
    state["final"] = f"You are {state["age"]} years old!"
    return state