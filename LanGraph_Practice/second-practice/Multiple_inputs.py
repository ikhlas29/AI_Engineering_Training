from typing import TypedDict, List
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    values:List[int]    #for multiple keys
    name: str
    result: str

def process_values(state: AgentState):  #parsing the state, and return the updated state 
    """This funstion handles multiple different inputs"""
    state["result"]= f"Hi there {state['name']}! Your sum = {sum(state['values'])}"
    return state

#creating Graph
graph = StateGraph(AgentState)
graph.add_node("processor", process_values)
graph.set_entry_point("processor")
graph.set_finish_point("processor")

app = graph.compile()

#visualizing part
#Generate mermaid diagram
mermaid = app.get_graph().draw_mermaid()
print(mermaid)

#save it to a file
with open("workflow.mmd", "w", encoding="utf-8") as f:
    f.write(mermaid)

#run and print the message result 
result = app.invoke({"name": "Bob", "values": [10, 20, 30, 40]})
print(result["result"])
