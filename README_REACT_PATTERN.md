# ReAct Pattern – Simplified with LangGraph

A beginner-friendly implementation of the **ReAct (Reasoning + Acting) Pattern** using LangGraph, LangChain, and OpenAI.

The objective of this repository is to simplify agentic AI concepts and help newcomers understand how an LLM interacts with external tools, processes their results, and solves multi-step problems.

## 1. What is the ReAct Pattern?

ReAct stands for **Reasoning + Acting**.

In simple terms, instead of directly generating an answer, an AI agent can decide what action to perform, execute that action using a tool, observe the result, and determine what to do next.

This process continues until the agent has enough information to generate the final answer.

- **Reasoning:** Decide what needs to be done.
- **Acting:** Execute the appropriate tool.
- **Observation:** Receive and process the tool's result.
- **Repeat:** Determine whether another action is required.
- **Final Answer:** Return the result to the user.

Think of it as an AI that doesn't just answer questions but actively works towards solving them.

## 2. Why is the ReAct Pattern Important?

Traditional LLMs primarily generate responses based on their learned knowledge. However, real-world problems often require external information, calculations, and multiple actions.

The ReAct pattern enables:

- **Dynamic decision-making:** Selects appropriate tools based on the user's query.
- **Multi-step problem-solving:** Breaks complex problems into smaller tasks.
- **External tool integration:** Interacts with APIs, databases, calculators, and search engines.
- **Improved accuracy:** Can reduce hallucinations by grounding answers in tool results.
- **Adaptive execution:** Determines the next action based on previous results.
- **Agentic behaviour:** Enables AI systems to perform actions rather than simply generate text.

ReAct is one of the foundational patterns for building AI agents.

## 3. How Does ReAct Work?

Consider the following user query:

> Multiply 12 by 2, subtract 1, divide by 4, and add 12.

Instead of performing the entire calculation directly, the agent can execute individual tools sequentially.

| Step | Action | Observation |
|---|---|---|
| 1 | multiply(12, 2) | 24 |
| 2 | subtract(24, 1) | 23 |
| 3 | divide(23, 4) | 5.75 |
| 4 | add(5.75, 12) | 17.75 |

**Expected final answer: 17.75**

Each tool's output becomes available to the LLM for determining the next action.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | LLM and tool integration |
| LangGraph | Agent workflow and orchestration |
| OpenAI GPT-4o | Reasoning and tool selection |
| Python-dotenv | Environment variable management |

## 5. Understanding the Implementation

### ChatOpenAI

Initializes the LLM responsible for interpreting user queries and selecting appropriate tools.

### Tool Binding

The `bind_tools()` method makes the following mathematical tools available to the LLM:

- Addition
- Subtraction
- Multiplication
- Division

### MessagesState

Maintains the conversation history, including user messages, assistant messages, tool calls, and tool responses throughout graph execution.

### StateGraph

Defines the agent's workflow using nodes and edges.

### ToolNode

Executes the tools requested by the LLM and returns their results.

### Conditional Edges

The `tools_condition` function determines the next execution path:

- If the LLM requests a tool, route execution to the tool node.
- If no tool is requested, terminate the workflow.

### ReAct Loop

After executing a tool, the workflow returns to the LLM.

The LLM evaluates the available results and decides whether another tool is required or the final answer can be generated.

This creates the iterative Reasoning → Acting → Observation cycle.

## 6. Installation and Setup

### Install dependencies

`pip install langchain langchain-openai langgraph python-dotenv ipython`

### Configure environment variables

Create a `.env` file in the root directory.

`OPENAI_API_KEY=your_openai_api_key`

Ensure that the `.env` file is included in `.gitignore` to prevent exposing your API key.

### Run the application

`python main.py`

Replace `main.py` with your actual Python filename if different.

## 7. Real-World Use Cases

The same pattern can be extended beyond mathematical operations to build:

- Research agents
- Customer support agents
- Database query agents
- Financial analysis agents
- RAG-based agents
- Automated workflow assistants
- Web search agents

## 8. Key Learning Outcomes

By exploring this repository, you will understand:

- How LLM tool calling works.
- How AI agents select appropriate tools.
- How LangGraph manages state.
- How conditional edges control execution.
- How iterative agent workflows operate.
- How the ReAct pattern enables multi-step problem-solving.

## 9. Production Considerations

This implementation is intentionally kept simple for learning purposes.

For production-ready applications, consider adding tool error handling, input validation, execution limits, logging, guardrails, and human-in-the-loop approval where necessary.

## Conclusion

The ReAct pattern transforms an LLM from a passive response generator into a system capable of making decisions, interacting with tools, and solving multi-step problems.

**The goal of this repository is simple: making complex AI concepts easier to understand, one implementation at a time.**



If you find this repository helpful, consider giving it a ⭐.


Happy Learning!



