# Multiple Schemas in LangGraph – Simplified

A beginner-friendly implementation demonstrating how to use multiple schemas in LangGraph to separate input, internal state, and output.

The objective of this repository is to simplify LangGraph concepts through practical, easy-to-understand code examples.

## 1. What Are Multiple Schemas in LangGraph?

Multiple schemas allow developers to define different data structures for different stages of a graph's execution.

In simple terms, they help control:

- What data enters the graph.
- What data is used internally by the nodes.
- What data is returned to the user.

Instead of using a single schema for everything, LangGraph allows us to separate these responsibilities.

## 2. Types of Schemas

| Schema | Purpose |
|---|---|
| Input Schema | Defines the data accepted by the graph. |
| Overall State Schema | Defines the shared state used during internal processing. |
| Output Schema | Defines the data returned after graph execution. |
| Context Schema | Provides runtime information and dependencies to nodes. |

This implementation focuses on the first three schemas.

## 3. Why Are Multiple Schemas Required?

Consider a real-world AI application that performs multiple operations before generating a response.

Internally, the application may contain retrieved documents, tool responses, intermediate results, metadata, and processing notes.

However, the user may only need the final answer.

Multiple schemas allow us to maintain the necessary internal information without including everything in the final response.

They are not mandatory, but they are particularly useful when building complex AI workflows with clearly defined input and output interfaces.

## 4. What Problems Do Multiple Schemas Solve?

| Problem | Solution |
|---|---|
| Unnecessary data in the final response | Return only fields defined in the output schema. |
| Complex input structures | Accept only the required input fields. |
| Mixing internal and external data | Separate internal processing from public interfaces. |
| Difficult-to-maintain workflows | Establish clear data contracts. |
| Unnecessarily large API responses | Exclude intermediate results from the final output. |
| Tight coupling between internal state and API responses | Allow internal state to evolve independently. |

## 5. Understanding the Implementation

### Input Schema

Defines what the graph receives from the user.

`InputState` contains:

- question: str

### Overall State Schema

Defines the shared state available to the graph during execution.

`OverallState` contains:

- question: str
- answer: str
- notes: str

The notes field represents intermediate information used internally.

### Output Schema

Defines what the graph returns after completing execution.

`OutputState` contains:

- answer: str

Even though the overall state contains additional information, only the answer is returned.

## 6. Graph Workflow

START → thinking_node → answer_node → END

### thinking_node

Simulates an intermediate processing step and updates the answer and notes fields.

### answer_node

Updates the answer field with the final response.

### StateGraph

The graph is initialized using three different schemas:

`StateGraph(OverallState, input_schema=InputState, output_schema=OutputState)`

This configuration separates the graph's input, internal state, and output.

## 7. Execution Example

**User Input:**

`{"question": "hi"}`

**State after thinking_node:**

`{"question": "hi", "answer": "bye", "notes": "... his name is Lance"}`

**State after answer_node:**

`{"question": "hi", "answer": "bye Lance", "notes": "... his name is Lance"}`

**Final Output:**

`{"answer": "bye Lance"}`

Notice that the question and notes fields remain part of the internal state but are excluded from the final output.

This demonstrates how multiple schemas control the graph's external data interface.

## 8. Single Schema vs. Multiple Schemas

| Single Schema | Multiple Schemas |
|---|---|
| Common schema for input, state and output by default | Separate input, state and output definitions |
| All state fields may appear in the output | Controlled output fields |
| Suitable for simple workflows | Suitable for complex workflows |
| Less separation of responsibilities | Clear separation of responsibilities |
| Simpler initial implementation | More flexible API design |

## 9. Real-World Use Cases

Multiple schemas are particularly useful in:

- **RAG applications:** Keep retrieved documents and metadata internal while returning the generated answer.
- **ReAct agents:** Exclude intermediate tool calls and tool responses from the final output.
- **Multi-agent systems:** Maintain inter-agent communication internally.
- **Customer support agents:** Separate internal processing notes from customer-facing responses.
- **Enterprise AI applications:** Establish clean and consistent API contracts.

## 10. Installation and Setup

Install the required dependencies:

`pip install langgraph typing-extensions`

Run the Python file:

`python main.py`

Replace main.py with your actual filename if different.

This demonstration does not require an OpenAI API key because it uses predefined responses instead of actual LLM calls.

## 11. Key Learning Outcomes

By exploring this repository, you will understand:

- What multiple schemas are in LangGraph.
- How input, internal state, and output schemas differ.
- How state flows between graph nodes.
- How to control the final output.
- Why schema separation is important in production-grade AI applications.

## Conclusion

Multiple schemas provide a structured approach to managing data within LangGraph workflows.

They allow developers to build AI applications with clean interfaces, controlled outputs, and better separation of responsibilities.

**Accept what is needed. Process what is necessary. Return what is relevant.**

The goal of this repository is to make complex AI concepts easier to understand, one implementation at a time.

If you find this repository helpful, consider giving it a ⭐.

Happy Learning!