# Learn AI Agents — LangChain & LangGraph Lab

A hands-on collection of small, focused Python scripts exploring **LangChain**, **LangGraph**, structured outputs, tool calling, and LLM providers (**Groq** and **NVIDIA AI Endpoints**).

## Repository Contents

### `langchain/` — Core Building Blocks
| Script | What It Covers |
| :--- | :--- |
| `1_main.py` | Basic LLM invocation using `langchain-nvidia-ai-endpoints` (`ChatNVIDIA`) |
| `1_mainwithgroq.py` | Basic LLM invocation & prompt templates using `ChatGroq` (`qwen/qwen3.6-27b`) |
| `groqintegration.py` | Minimal `ChatGroq` setup (`qwen/qwen3-32b`) with parsed reasoning |
| `2_parser.py` | Enforcing JSON output with `JsonOutputParser` and system prompts |
| `3_tools.py` | Defining custom `@tool` functions (`add`, `multiply`) with `ChatNVIDIA` |
| `4_agent.py` | Creating a tool-using agent via `langchain.agents.create_agent` |
| `document_loader.py` | Loading documents with `TextLoader` and `PyPDFLoader` |

### `langgraph/` — Graph Workflows
| Script | What It Covers |
| :--- | :--- |
| `1_basicgraph.py` | First LangGraph workflow with `ChatGroq` and Pydantic models |
| `2_parallelgraph.py` | Parallel node execution using `TypedDict` state |
| `3_conditionalgraph.py` | Conditional routing with `StateGraph`, `START`, and `END` |

### `voiceagent/`
- `basic_voiceagent.py` — Placeholder file *(work in progress)*.

## Setup

1. Create a virtual environment and install the packages you need:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   pip install python-dotenv pydantic langchain langchain-core langchain-community langchain-groq langchain-nvidia-ai-endpoints langgraph pypdf
   ```
2. Add your API keys to a `.env` file:
   ```env
   GROQ_API_KEY=your_groq_api_key
   NVIDIA_API_KEY=your_nvidia_api_key
   ```
3. Run any script directly:
   ```bash
   python langgraph/3_conditionalgraph.py
   ```
