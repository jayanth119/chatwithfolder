Perfect 👍 Adding **Mermaid diagrams** makes your README much more visual and professional
# 📦 MCP Repo Client with Gemini

This project provides a **Multi-Server MCP client** that connects to your repository via a custom MCP server, and then uses **Gemini (via LangChain)** to explore, summarize, and analyze code.

---

## ⚙️ Features

* Launches an **MCP server** that exposes repository tools (`count_files`, `read_file`, etc.).
* Uses **Gemini (Google Generative AI)** to:

  * Count files
  * Read and summarize code
  * Analyze the repository interactively
* Debug utilities to explore directory structure and files.

---

## 🛠️ Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jayanth119/chatwithfolder.git
cd chatwithfile
```

### 2. Create & Activate a Virtual Environment

```bash
python3 -m venv env
source env/bin/activate     # macOS/Linux
env\Scripts\activate        # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Variables

Create a `.env` file in the project root with your Google API key:

```
GOOGLE_API_KEY=your_google_api_key_here
```

---

## ▶️ Running the Project

### Start the Client

Run the client with your repository path:

```bash
python client.py --repo-path /absolute/path/to/your/repo
```

If no `--repo-path` is provided, it defaults to the **current working directory**.

---

## 📝 Example Run

```bash
🚀 Starting MCP Client
📁 Repository path: /Users/jayanth/Desktop/chatwithfile
🔧 Server script: /Users/jayanth/Desktop/chatwithfile/tools/doctools.py

🛠️  Received tools from MCP server: ['count_files', 'read_file']

📊 Task 1: Counting files...
Agent response (file count): "There are 12 files in the repository."

📄 Task 2: Reading and summarizing tools/doctools.py...
✅ Successfully fetched 1500 characters
🤖 Agent response: "This file defines helper tools for reading files safely…"
```

---

## 📂 Project Structure

```
chatwithfile/
│── clients/         # Client scripts
│   └── client.py    # MCP client that connects to Gemini
│
│── tools/           # MCP server tools
│   └── doctools.py  # Provides repo tools (count_files, read_file, etc.)
│
│── .env             # API keys
│── requirements.txt # Python dependencies
│── README.md        # This file
```

---

## ✅ Requirements

* Python **3.9+**
* Google API key for **Gemini**
* Virtual environment recommended

---

## 📌 Notes

* File reading is **capped at 200KB** to prevent large transfers.
* Supports `.py`, `.txt`, and other text-based files.
* For debugging, the client can **list directories** and print repo contents.

---

## 📊 Software Diagrams (Mermaid)

### 1. System Architecture

```mermaid
flowchart LR
    U[User] --> C[client.py]
    C -->|launches| S[doctools.py MCP Server]
    S -->|tools: count_files, read_file| R[Repository Files]
    C -->|calls API| G[Gemini (LangChain)]
    G -->|responses| C
```

---

### 2. Sequence Flow

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client (client.py)
    participant S as MCP Server (doctools.py)
    participant G as Gemini API
    
    U->>C: Run "python client.py --repo-path ..."
    C->>S: Start MCP server (stdio)
    C->>S: Call tool: count_files
    S->>R: Count files in repo
    S-->>C: Return file count
    C->>G: "Summarize repository"
    G-->>C: Summary response
    C-->>U: Display results
```

---

### 3. Component Diagram

```mermaid
classDiagram
    class Client {
        + main()
        + debug_server_setup()
        + find_python_files()
    }
    class MCPServer {
        + count_files()
        + read_file()
    }
    class Gemini {
        + ChatGoogleGenerativeAI
        + Summarize()
        + Analyze()
    }
    class Repository {
        + Files
        + Directories
    }

    Client --> MCPServer
    MCPServer --> Repository
    Client --> Gemini
```

