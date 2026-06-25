# 🦜🔗 LangChain Learning Repository

A hands-on, structured learning repository covering core LangChain concepts with practical Python examples — from LLMs and Chat Models to Chains, Runnables, Output Parsers, and more.

> **Repository:** [github.com/Basma-Naghman/LANGCHAIN_LEARNING](https://github.com/Basma-Naghman/LANGCHAIN_LEARNING)

---

## 📁 Repository Structure

```
LANGCHAIN_LEARNING/
│
├── 1.LLMs/
│   └── llm_demo.py                          # Basic LLM invocation demo
│
├── 2.ChatModels/
│   ├── chatmodel_openai.py                  # Chat with OpenAI (GPT)
│   ├── chatmodel_claud.py                   # Chat with Anthropic Claude
│   ├── chatmodel_huggingface_api.py         # Chat via HuggingFace Inference API
│   └── chatmodel_hf_local.py               # Chat using a local HuggingFace model
│
├── 3.EmbeddingModels/
│   └── embedding_openai_query.py            # Generate & query OpenAI embeddings
│
├── Langchain_prompts/
│   ├── chat_prompt_template.py              # ChatPromptTemplate usage
│   ├── messages.py                          # HumanMessage, SystemMessage, AIMessage
│   └── chatbot.py                           # Simple chatbot with prompt templates
│
├── Langchain_Output_parsers/
│   ├── without_stroutput_parser.py          # Raw model output (no parser)
│   ├── Str_output_parser.py                 # StrOutputParser
│   ├── 2.Json_output_parser.py             # JsonOutputParser
│   ├── 3.structured_output_parser.py       # StructuredOutputParser
│   └── pydantic_output_parser.py            # PydanticOutputParser
│
├── Langchain_Structured_output/
│   ├── with_structured_output_pydantic.py   # Structured output via Pydantic
│   ├── with_structured_output_typeddict.py  # Structured output via TypedDict
│   ├── with_structured_output_json.py       # Structured output via JSON schema
│   ├── typeddict.py                         # TypedDict schema definition
│   └── json_schema.json                     # JSON schema example
│
├── Chains_langchain/
│   ├── 1.simple_chain.py                    # Basic LCEL chain (prompt → model → parser)
│   ├── 2.Sequential_chain.py               # Sequential chaining of multiple steps
│   ├── 3.Parallel_chian.py                 # Parallel execution of chains
│   └── 4.Conditional_chain.py              # Conditional / branching chains
│
├── Runnable_langchain/
│   ├── Runnable_sequence.py                 # RunnableSequence
│   ├── Runnable_parallel.py                 # RunnableParallel
│   ├── Runnable_passthrough.py              # RunnablePassthrough
│   ├── Runnable_lambda.py                   # RunnableLambda
│   └── Runnable_Branch.py                   # RunnableBranch (conditional routing)
│
├── test.py                                  # Scratch / test file
├── requirements.txt                         # Python dependencies
├── .env.example                             # Environment variable template
└── .gitignore
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Basma-Naghman/LANGCHAIN_LEARNING.git
cd LANGCHAIN_LEARNING
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Copy the example env file and fill in your API keys:

```bash
cp .env.example .env
```

Open `.env` and add your keys:

```env
GROQ_API_KEY=your_groq_key_here
OPENAI_API_KEY=your_openai_key_here        # for OpenAI examples
ANTHROPIC_API_KEY=your_anthropic_key_here  # for Claude examples
HUGGINGFACEHUB_API_TOKEN=your_hf_token    # for HuggingFace examples
```

### 5. Run Any Example

```bash
python 1.LLMs/llm_demo.py
python 2.ChatModels/chatmodel_openai.py
python Chains_langchain/1.simple_chain.py
```

---

## 📚 What You'll Learn

| Module | Topics Covered |
|---|---|
| **LLMs** | Direct LLM invocation, basic prompting |
| **Chat Models** | OpenAI, Claude, HuggingFace (API & local) |
| **Embedding Models** | Text embeddings, semantic search |
| **Prompts** | ChatPromptTemplate, message types, chatbot design |
| **Output Parsers** | String, JSON, Structured, Pydantic parsers |
| **Structured Output** | Pydantic, TypedDict, JSON schema approaches |
| **Chains** | Simple, Sequential, Parallel, Conditional chains |
| **Runnables** | Sequence, Parallel, Passthrough, Lambda, Branch |

---

## 🛠️ Tech Stack

- **LangChain** — Core framework
- **OpenAI** — GPT models & embeddings
- **Anthropic** — Claude models
- **HuggingFace** — Open-source models (API & local)
- **Groq** — Fast LLM inference
- **Google Generative AI** — Gemini models
- **Python-dotenv** — Environment variable management
- **Pydantic / NumPy / scikit-learn** — Data modeling & ML utilities

---

## 🤝 Contributing

Feel free to fork this repo, open issues, or submit pull requests if you'd like to add more examples or fix anything!

---

## 👩‍💻 Author

**Basma Naghman**  
[GitHub](https://github.com/Basma-Naghman)

---

## ⭐ Support

If you find this repo helpful, please give it a ⭐ on GitHub — it means a lot!
