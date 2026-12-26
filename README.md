# Agentic AI using LangGraph (with Google Gemini)

Hands-on notebooks, Streamlit applications, and end-to-end multi-agent systems built while completing the **CampusX Agentic AI using LangGraph** curriculum (all 30 videos including bonus RAG capstones), adapted for **Google Colab** and **Gemini (`gemini-3.5-flash-lite` & `gemini-embedding-001`)**.

---

## Core Concepts (Videos 1–4)
* **Agentic AI vs. Traditional Workflows:** Moving from rigid, single-pass chains (DAGs) to stateful, cyclic graphs capable of planning, tool use, self-reflection, and human-in-the-loop collaboration.
* **LangGraph Building Blocks:**
  * **State (`TypedDict` / `Pydantic`):** Shared memory schema passed between nodes across Pregel super-steps.
  * **Nodes:** Python functions or LLM calls that read and return partial updates to graph state.
  * **Edges:** Normal edges (`add_edge`), dynamic routing (`add_conditional_edges`), and runtime Map-Reduce parallelism (`Send` API).
  * **Reducers (`Annotated[list, add_messages]` / `operator.add`):** Rules defining how concurrent or sequential node updates merge into state.

---

## Repository Structure & Progress Tracker

### 1. Core Graph Workflows (`01-core-workflows/`)
- [x] `01_sequential_workflows.ipynb` — Building `StateGraph` pipelines, nodes, edges, and multi-step prompt chaining *(Video 5)*.
- [x] `02_parallel_workflows.ipynb` — Concurrent branch execution and state reducer functions *(Video 6)*.
- [x] `03_conditional_workflows.ipynb` — Dynamic routing with `add_conditional_edges` and structured output decisions *(Video 7)*.
- [x] `04_iterative_workflows.ipynb` — Cyclic graphs, self-reflection, and evaluator-optimizer refinement loops *(Video 8)*.

### 2. Chatbot, Persistence & UI (`02-chatbot-persistence-and-ui/`)
- [x] `01_basic_langgraph_chatbot.ipynb` — Multi-turn conversational chatbot using `BaseMessage` and `add_messages` *(Video 9)*.
- [x] `02_persistence_and_time_travel.ipynb` — Memory checkpointers (`InMemorySaver`), `thread_id`, state inspection, replay, and time travel *(Video 10)*.
- [x] `03_streamlit_chatbot_launcher.ipynb`, `langgraph_backend.py`, & `streamlit_frontend.py` — Decoupled LangGraph backend and Streamlit chat UI *(Video 11)*.
- [x] `04_streaming_in_langgraph.ipynb` & `streamlit_frontend_streaming.py` — Token-by-token streaming with `stream_mode="messages"` and `st.write_stream()` *(Video 12)*.
- [x] `05_resume_chat_feature.ipynb` & `streamlit_frontend_threading.py` — Multi-thread sidebar, dynamic `uuid4()` sessions, and resuming past chats via `get_state()` *(Video 13)*.
- [x] `06_sqlite_database_integration.ipynb`, `langgraph_database_backend.py`, & `streamlit_frontend_database.py` — Persistent disk storage across refreshes/restarts using `SqliteSaver` *(Video 14)*.

### 3. Observability with LangSmith (`03-observability-with-langsmith/`)
- [x] `01_langsmith_integration.ipynb` — End-to-end waterfall tracing, latency/token monitoring, custom tags/metadata, and `@traceable` spans with LangSmith *(Videos 15 & 16)*.

### 4. Tools, MCP & Agentic RAG (`04-tools-mcp-and-rag/`)
- [x] `01_tools_in_langgraph.ipynb` — Binding tools, `ToolNode`, `tools_condition`, and multi-tool chaining *(Video 17)*.
- [x] `02_mcp_client_langgraph.ipynb` — Connecting Model Context Protocol (MCP) servers to LangGraph via `MultiServerMCPClient` *(Video 18)*.
- [x] `03_rag_using_langgraph.ipynb` — Building an Agentic RAG retriever tool with FAISS and `gemini-embedding-001` *(Video 19)*.

### 5. Advanced Graph Patterns (`05-advanced-patterns/`)
- [x] `01_human_in_the_loop.ipynb` — Human-in-the-loop (HITL) approval gates using `interrupt()` and `Command(resume=...)` *(Video 20)*.
- [x] `02_subgraphs_in_langgraph.ipynb` — Modular parent–child graphs with both shared-state and isolated-state wrapper patterns *(Video 21)*.

### 6. Memory Systems (`06-memory-systems/`)
- [x] `01_short_term_memory.ipynb` — Sliding window trimming (`trim_messages`), state pruning (`RemoveMessage`), and rolling conversation summarization *(Videos 22 & 23)*.
- [x] `02_long_term_memory.ipynb` — Cross-thread user profile stores (`InMemoryStore`), namespaces, and semantic recall *(Video 24)*.

### 7. Capstone Projects (`07-capstone-projects/`)
- [x] `01_blog_writing_agent.ipynb` — End-to-end Orchestrator–Worker AI Agent that plans, researches via Wikipedia/web APIs, spawns parallel writers via `Send()`, and compiles Markdown blogs *(Videos 25–28)*.
- [x] `02_corrective_rag.ipynb` — Corrective RAG (CRAG) pipeline with document relevance grading, query rewriting, and external search fallback *(Bonus Video 29)*.
- [x] `03_self_rag.ipynb` — Self-RAG pipeline with cyclic query re-retrieval, hallucination checking, and answer usefulness grading *(Bonus Video 30)*.

---

## Tech Stack
* **Orchestration & Observability:** LangGraph, LangChain Core, LangSmith, MCP (`langchain-mcp-adapters`)
* **Models:** Google Gemini (`gemini-3.5-flash-lite` & `gemini-embedding-001`)
* **Persistence & Vector Search:** SQLite (`langgraph-checkpoint-sqlite`), FAISS
* **UI & Environment:** Streamlit, Google Colab (using Colab Secrets for API keys)

