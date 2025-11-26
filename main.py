from langgraph.graph import StateGraph,START,END
from langgraph.prebuilt import tools_condition, ToolNode
from src.states import AgentState
from src.tools import llm_with_tools,tools
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import HumanMessage

memory = MemorySaver()


def tool_calling_llm(state: AgentState) -> AgentState:
    """Call the LLM to get the result"""
    messages = state["messages"]
    llm_response = llm_with_tools.invoke(messages)
    return {"messages": [llm_response]}


builder = StateGraph(AgentState)
builder.add_node("tool_calling_llm", tool_calling_llm)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "tool_calling_llm")
builder.add_conditional_edges(
    "tool_calling_llm",
    tools_condition,
)
builder.add_edge("tools", "tool_calling_llm")
builder.add_edge("tool_calling_llm", END)
workflow = builder.compile(checkpointer=memory)

if __name__ == "__main__":
    while True:
        user_input = input("Enter your message: ")
        if user_input == "exit":
            break
        user_input = [HumanMessage(content=user_input)]
        config={"configurable":{"thread_id":"session4"}}
        message=workflow.invoke({"messages": user_input},config=config)

        for msg in message["messages"]:
            msg.pretty_print()