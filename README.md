# StreamOllama
Connect Streamlit (running locally) to Ollama (running in Docker). Interact with local LLMs through an easy-to-use web interface.

This project demonstrates how to build a simple local interface for large language models (LLMs) using **Streamlit** as the frontend and **Ollama** (running in Docker) as the model backend. The Streamlit app communicates with the Ollama API to generate responses from a locally hosted model — all without any cloud dependencies.

---

## ⚙️ Getting Started

Follow these steps to set up and run the project locally:

### 1. Pull the latest Ollama Docker image

```bash
docker pull ollama/ollama
```

### 2. Run the Ollama container

```bash
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
```

This starts Ollama in a detached container, exposes it on port `11434`, and mounts a persistent volume for models.

### 3. Pull a model inside the running container

```bash
docker exec -it ollama ollama pull qwen3:0.6b
```

You can replace `qwen3:0.6b` with any other supported model if desired.

### 4. Install required Python packages

```bash
pip install langchain langchain-ollama streamlit
```

### 5. Run the Streamlit application locally

```bash
streamlit run streamlit-app.py
```

Once the app launches, open the provided local URL in your browser to interact with the model through Streamlit.

---

Would you like me to add a short “**How It Works**” section (diagram-style or text summary) to include in your README as well? It can help people quickly understand the architecture (Streamlit → Ollama API → Model).
