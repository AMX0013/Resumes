# Browser-Use MCP with Locally Running Laya Model

An end-to-end Model Context Protocol (MCP) server that empowers AI orchestrators (such as **Antigravity**, **Claude**, or **Cursor**) to automate job applications and web tasks using a **locally running Laya System 1 decision model**.

---

## 1. What is the Laya Model?

**Laya** (originated by ConvAI Innovations and fine-tuned for web agents in `cklxx/laya-browser` and `abedinia/laya-web-agent`) is an open-source, non-autoregressive **System 1 decision model** built on a 421M parameter `ModernBERT-large` backbone:

* **Sub-20ms to 50ms Decision Latency:** Rather than waiting seconds for large vision-language models (VLMs) to reason in prose, Laya evaluates the structured DOM / accessibility table and outputs calibrated probabilities for actions in a single forward pass.
* **Deterministic Action Grammar:** Directly maps browser states to concrete actions:
  $$\text{Action} \in \{\text{CLICK}, \text{TYPE\_TEXT}, \text{UPLOAD\_FILE}, \text{SELECT}, \text{NAVIGATE}, \text{DONE}\}$$
* **100% Local & Cost-Free:** Runs on consumer GPUs (e.g., RTX 3060/4070) or CPU, eliminating API costs and privacy risks associated with uploading resumes and passwords to third-party clouds.
* **Drop-in Decision Head:** Acts as an open-weight drop-in replacement for TypeSafe's Jev model in frameworks like `browser-use/jev-ultrafast`.

---

## 2. Architecture Overview

```
 ┌────────────────────────────────────────────────────────┐
 │           AI Orchestrator (Antigravity)                │
 │  Prompt: "Apply for job at URL with resume.pdf & creds"│
 └───────────────────────────┬────────────────────────────┘
                             │ (MCP Protocol / stdio)
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │          FastMCP Server (mcp_server.py)                │
 │   Exposes: apply_for_job, execute_browser_task         │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │      Browser Agent (browser_agent.py - Playwright)     │
 │   - Manages Chromium session                           │
 │   - Extracts indexed DOM elements                      │
 │   - Injects credentials & attaches Resume PDF          │
 └───────────────────────────┬────────────────────────────┘
                             │ HTTP POST /predict (Port 8791)
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │      Local Laya Model (run_laya_model.py)              │
 │   - Model: cklxx/laya-browser (ModernBERT-large 421M)  │
 │   - Fast System 1 probability decisions (<35ms)        │
 └────────────────────────────────────────────────────────┘
```

---

## 3. Directory Structure

```
scripts/laya_browser_mcp/
├── mcp_server.py           # FastMCP stdio server exposing agent tools
├── browser_agent.py        # Playwright automation engine + ATS workflow handler
├── laya_decision_engine.py # Interface to local Laya server (with ATS fallback)
├── run_laya_model.py       # Local Laya model server daemon (Port 8791)
├── test_apply.py           # End-to-end verification script
├── mcp_config.json         # Ready-to-use Antigravity MCP config
└── README.md               # This documentation
```

---

## 4. Quickstart Guide

### Step 1: Start the Local Laya Decision Server

Run the local Laya decision server (defaults to port `8791`):

```bash
uv run python scripts/laya_browser_mcp/run_laya_model.py
```

To automatically pull model weights from Hugging Face:
```bash
uv run python scripts/laya_browser_mcp/run_laya_model.py --download-weights
```

*(Note: Even if the weights are downloading, the agent features an integrated ATS heuristic fallback that allows immediate application filling without interruptions).*

### Step 2: Configure Antigravity MCP Server

Add this server to your Antigravity configuration file at:
`C:\Users\Amudh\.gemini\config\mcp_config.json`

```json
{
  "mcpServers": {
    "laya-browser": {
      "command": "uv",
      "args": [
        "run",
        "--with",
        "mcp[cli]",
        "--with",
        "playwright",
        "python",
        "C:\\Users\\Amudh\\OneDrive\\Documents\\Github\\Resumes\\scripts\\laya_browser_mcp\\mcp_server.py"
      ],
      "env": {
        "LAYA_ENDPOINT": "http://127.0.0.1:8791/predict"
      }
    }
  }
}
```

### Step 3: Run the Verification Test

Verify that Chromium, the Laya decision head, PDF injection, and credential typing work together:

```bash
uv run --with playwright python scripts/laya_browser_mcp/test_apply.py
```

---

## 5. How You Task Antigravity to Apply for Jobs

Once configured in `mcp_config.json`, Antigravity has the `apply_for_job` tool available directly. You can simply say:

> "Apply for the Senior Software Engineer position at `https://boards.greenhouse.io/...` using my resume `Resumes\6\base\AmudheswaranResume26.pdf`, email `amudh@example.com`, and password `MySecurePassword123`."

Antigravity invokes:
```json
{
  "careers_url": "https://boards.greenhouse.io/example/jobs/12345",
  "resume_pdf_path": "C:\\Users\\Amudh\\OneDrive\\Documents\\Github\\Resumes\\Resumes\\6\\base\\AmudheswaranResume26.pdf",
  "email": "amudh@example.com",
  "password": "MySecurePassword123",
  "full_name": "Amudheswaran",
  "auto_submit": false
}
```

The agent will:
1. Launch Chromium and navigate to the application page.
2. Ingest DOM interactive elements into the Laya decision pipeline.
3. Automatically detect file upload selectors and upload the PDF resume via Playwright `set_input_files`.
4. Enter account credentials, contact info, and required fields.
5. Capture a full-page verification screenshot (`job_application_snapshot.png`) and pause prior to final submission if `auto_submit=false`.
