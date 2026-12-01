from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition

load_dotenv()

def multiply(a:float,b:float)->float:
    """
    Multiply a and b
    Args:
    a: first float
    g: second float
    """
    return a*b


def subtract(a:float,b:float)->float:
    """
    Subtract a and b
    Args:
    a: first float
    g: second float
    """
    return a-b


def add(a:float,b:float)->float:
    """
    add a and b
    Args:
    a: first float
    g: second float
    """
    return a+b


def divide(a:float,b:float)->float:
    """
    divide a and b
    Args:
    a: first float
    g: second float
    """
    return a/b

llm=ChatOpenAI(model="gpt-4o")
llm_with_tools=llm.bind_tools([multiply,add,subtract,divide])



# Node
def tool_calling_llm(state: MessagesState):
    return {"messages": [llm_with_tools.invoke(state["messages"])]}

builder = StateGraph(MessagesState)
builder.add_node("tool_calling_llm", tool_calling_llm)
builder.add_node("tools", ToolNode([multiply,add,subtract,divide]))
builder.add_edge(START, "tool_calling_llm")
builder.add_conditional_edges(
    "tool_calling_llm",
    # If the latest message (result) from assistant is a tool call -> tools_condition routes to tools
    # If the latest message (result) from assistant is a not a tool call -> tools_condition routes to END
    tools_condition,
)
builder.add_edge("tools", "tool_calling_llm")
graph = builder.compile()


from langchain_core.messages import HumanMessage
messages = [HumanMessage(content="Hello, what is 12 multiplied by 2 and subtract by 1 and divide by 4 and add by 12")]
messages = graph.invoke({"messages": messages})
for m in messages['messages']:
    m.pretty_print()