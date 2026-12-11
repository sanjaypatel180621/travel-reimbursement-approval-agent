# Travel Reimbursement Approval Agent

An AI-assisted Travel Reimbursement Approval Agent built using Python, Jupyter Notebook, and an optional local LLM powered by Ollama (`llama3.1:8b`).

The solution evaluates employee travel reimbursement claims against predefined travel policies, validates supporting documents, checks reimbursement limits, and generates structured approval recommendations with explanations and audit evidence.

---

## 1. Project Overview

The Travel Reimbursement Approval Agent automates the initial assessment of employee travel reimbursement claims.

The agent evaluates claims using:

- Travel reimbursement policy knowledge base.
- Policy lookup and context retrieval.
- Receipt completeness validation.
- Per-diem and category limit validation.
- Duplicate claim detection.
- Approval threshold validation.
- Submission date validation.
- Optional LLM-based tool planning using Ollama.
- Deterministic policy-based decision engine.
- Audit trail and confidence indicators.
- Data-driven results dashboard.
- Structured JSON output.

### Supported Decisions

| Decision | Description |
|---|---|
| APPROVE | Claim complies with the applicable policies. |
| PARTIAL_APPROVE | Eligible expenses are approved, with policy excess deducted. |
| REJECT | All submitted expenses are ineligible. |
| MANUAL_REVIEW | Claim requires human verification or policy exception handling. |

---

## 2. Project Structure

```text
HCLTestCase/
│
├── .venv/
│
├── sanjaypatel.ipynb
│
├── requirements.txt
│
├── README.md
│
└── mcp_server.py
```

### Project Files

| File | Description |
|---|---|
| `sanjaypatel.ipynb` | Main Jupyter Notebook containing the reimbursement agent implementation. |
| `requirements.txt` | Python dependency configuration. |
| `README.md` | Project setup and execution documentation. |
| `mcp_server.py` | Optional MCP server exposing reimbursement tools. |
| `.venv/` | Python virtual environment. |

---

## 3. Prerequisites

Install the following software before running the project.

| Software | Requirement |
|---|---|
| Python | Python 3.10 or later |
| Visual Studio Code | Recommended IDE |
| Jupyter Extension | Required for notebook execution in VS Code |
| Python Extension | Required for Python development |
| Ollama | Optional, for local LLM integration |
| llama3.1:8b | Optional local language model |

### Install Python

Download Python from:

https://www.python.org/downloads/

During installation, enable:

`Add Python to PATH`

Verify the installation:

```powershell
python --version
```

```powershell
python -m pip --version
```

---

## 4. Clone or Open the Project

Open the project directory in Visual Studio Code.

Example:

```powershell
cd C:\Users\samp1\Downloads\HCLTestCase
```

Open VS Code:

```powershell
code .
```

Ensure that the project directory contains:

- `sanjaypatel.ipynb`
- `requirements.txt`
- `README.md`

---

## 5. Create a Python Virtual Environment

Creating a virtual environment keeps project dependencies isolated from the system Python installation.

Execute:

```powershell
py -m venv .venv
```

If the `.venv` folder already exists and is working, you can skip this step.

### Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, execute:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Activate the environment again:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

After successful activation, the terminal should display:

```text
(.venv) PS C:\Users\samp1\Downloads\HCLTestCase>
```

---

## 6. Install Project Dependencies

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

Install all dependencies from `requirements.txt`:

```powershell
python -m pip install -r requirements.txt
```

Install the Jupyter kernel package:

```powershell
python -m pip install ipykernel
```

Register the virtual environment as a Jupyter kernel:

```powershell
python -m ipykernel install --user --name travel-reimbursement --display-name "Python (Travel Reimbursement)"
```

### Required Python Packages

| Package | Purpose |
|---|---|
| pandas | Claim data processing and result analysis |
| matplotlib | Dashboard and data visualization |
| ipywidgets | Interactive notebook widgets, if used |
| ipykernel | Jupyter notebook kernel |
| mcp | Optional MCP server integration |

The MCP SDK is pinned below version 2 for compatibility with the `FastMCP` import used by the optional MCP server.

### Example requirements.txt

```text
pandas>=2.0
matplotlib>=3.7
ipywidgets>=8.0
ipykernel
mcp<2
```

---

## 7. Optional: Install and Configure Ollama

Ollama provides local LLM capabilities without depending on a paid external LLM API.

The notebook supports optional LLM-based tool planning using:

**Model:** `llama3.1:8b`

### Step 1: Install Ollama

Download Ollama for Windows:

https://ollama.com/download/windows

Install it and ensure the Ollama application is running.

Verify the installation:

```powershell
ollama --version
```

### Step 2: Download the LLM

Execute:

```powershell
ollama pull llama3.1:8b
```

Wait until the model download completes.

### Step 3: Verify the Model

Execute:

```powershell
ollama list
```

Expected model entry:

```text
NAME             ID              SIZE
llama3.1:8b      <model-id>       <model-size>
```

### Step 4: Test the Model

Execute:

```powershell
ollama run llama3.1:8b
```

Enter a sample prompt:

```text
Explain the travel reimbursement approval process.
```

Exit the interactive session:

```text
/bye
```

![Ollama Terminal](image.png)

### Step 5: Configure Environment Variables

In PowerShell:

```powershell
$env:OLLAMA_BASE_URL="http://localhost:11434"
$env:OLLAMA_MODEL="llama3.1:8b"
```

These settings apply to the current terminal session.

### Step 6: Configure the Notebook

In Cell 1 of `sanjaypatel.ipynb`, locate:

```python
OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.1:8b"
)
```

To enable Ollama directly in the notebook, configure:

```python
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3.1:8b"
```

Save the notebook.

### Step 7: Verify Ollama API Connectivity

Execute this test in a notebook cell:

```python
import urllib.request
import json

OLLAMA_BASE_URL = "http://localhost:11434"

url = f"{OLLAMA_BASE_URL}/api/tags"

try:
    with urllib.request.urlopen(url, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    print("Ollama API Connected Successfully!")

    print("Available Models:")

    for model in data.get("models", []):
        print(model["name"])

except Exception as error:
    print("Ollama Connection Failed:", str(error))
```

The model list should contain:

```text
llama3.1:8b
```

### Ollama Integration Design

The local LLM is used for constrained tool planning.

The LLM receives the claim context and selects tools from the predefined tool registry.

The final reimbursement calculations and decisions remain controlled by the deterministic Python policy engine.

If Ollama is unavailable or produces an invalid response, the notebook uses its deterministic tool-planning fallback.

Ollama is optional; the reimbursement engine can run without it.

---

## 8. Run sanjaypatel.ipynb

Follow these steps to execute the complete project.

### Step 1: Open the Notebook

Open:

```text
sanjaypatel.ipynb
```

in Visual Studio Code.

### Step 2: Select the Jupyter Kernel

Click **Select Kernel** in the top-right corner of the notebook.

Select:

```text
Python Environments
    └── Python (Travel Reimbursement)
```

Alternatively, select the Python interpreter located at:

```text
.venv\Scripts\python.exe
```

Ensure the selected kernel uses the project's virtual environment.

### Step 3: Run All Cells

Click:

```text
Run All
```

Execute the notebook from top to bottom.

Wait until all cells have completed successfully.

### Step 4: Review the Outputs

Review:

- Policy knowledge base initialization.
- Sample claim loading.
- Agent tool registration.
- Optional Ollama tool planning.
- Claim evaluation results.
- Test assertions.
- Dashboard visualizations.
- Audit trail.
- Final structured JSON output.

---

## 9. Agent Architecture and Workflow

The implementation follows a lightweight agentic workflow.

```text
                 Employee Travel Claims
                           |
                           v
                    Claim Intake
                           |
                           v
                  Policy Knowledge Base
                           |
                           v
                   Agent Tool Planner
                           |
                 +---------+---------+
                 |                   |
                 v                   v
           Ollama LLM          Deterministic
           (Optional)           Tool Planner
                 |                   |
                 +---------+---------+
                           |
                           v
                     Agent Tools
                           |
          +----------------+----------------+
          |                |                |
          v                v                v
      Policy Lookup   Receipt Check    Limit Checker
          |                |                |
          +----------------+----------------+
                           |
          +----------------+----------------+
          |                |                |
          v                v                v
     Duplicate Check  Approval Check   Date Validation
          |                |                |
          +----------------+----------------+
                           |
                           v
                Deterministic Decision Engine
                           |
                           v
                 Decision and Explanation
                           |
             +-------------+-------------+
             |             |             |
             v             v             v
          Dashboard    Audit Trail   JSON Results
```

---

## 10. Implemented Agent Tools

The notebook implements six callable tools.

| Tool | Responsibility |
|---|---|
| `policy_lookup` | Retrieves relevant reimbursement policy rules. |
| `receipt_completeness_check` | Checks whether mandatory receipts are attached. |
| `per_diem_limit_checker` | Validates meal, lodging, and ground transport limits. |
| `duplicate_claim_detector` | Checks duplicate claim IDs within the supplied claim batch. |
| `approval_threshold_checker` | Evaluates the approval authority threshold. |
| `submission_date_validator` | Checks the claim submission window. |

Each tool returns structured evidence used by the decision engine and audit trail.

---

## 11. Travel Reimbursement Policy Rules

The notebook uses the mock travel reimbursement policy from the assessment.

| Policy ID | Policy Description |
|---|---|
| POL-CAT-01 | Eligible reimbursement categories |
| POL-CAT-02 | Ineligible expense categories |
| POL-PD-01 | Meals maximum $75 per day |
| POL-PD-02 | Lodging maximum $200 per night |
| POL-PD-03 | Ground transport maximum $50 per day |
| POL-AIR-01 | Economy-class airfare requirement |
| POL-RCT-01 | Mandatory receipt requirements |
| POL-RCT-02 | Missing receipt manual-review handling |
| POL-APR-01 | Auto-approval tier up to $500 |
| POL-APR-02 | Manager approval tier above $500 and up to $2,000 |
| POL-APR-03 | Director/manual review tier above $2,000 |
| POL-TIME-01 | Claim submission within 30 days |

The policy IDs are included in the final results wherever relevant.

---

## 12. Sample Claim Evaluation

The notebook evaluates the five sample claims provided in Appendix B.

| Claim ID | Description | Expected Decision |
|---|---|---|
| CLM-001 | Industry conference | APPROVE |
| CLM-002 | Weekend hotel stay | REJECT |
| CLM-003 | Client site visit | PARTIAL_APPROVE |
| CLM-004 | International vendor negotiation | MANUAL_REVIEW |
| CLM-005 | Client dinner / business development | MANUAL_REVIEW |

### Expected Decision Summary

| Claim ID | Approved Amount | Deducted Amount | Decision |
|---|---:|---:|---|
| CLM-001 | $1,110 | $0 | APPROVE |
| CLM-002 | $0 | $380 | REJECT |
| CLM-003 | $840 | $100 | PARTIAL_APPROVE |
| CLM-004 | $0 | $0 | MANUAL_REVIEW |
| CLM-005 | $0 | $0 | MANUAL_REVIEW |

For manual-review claims, amounts remain pending rather than being treated as final approvals or deductions.

---

## 13. Dashboard and Audit Trail

### Results Dashboard

The notebook generates a data-driven dashboard using Matplotlib.

It displays:

- Number of claims by decision.
- Approved versus deducted amounts.
- Total claims evaluated.
- Total approved amount.
- Total deducted amount.
- Claims pending manual review.

### Audit Trail

The notebook records evidence associated with claim evaluation, including:

- Retrieved policy context.
- Tools executed.
- Intermediate validation results.
- Missing receipt information.
- Per-diem calculations.
- Approval threshold results.
- Submission date validation.
- Final decision and explanation.

To inspect a claim's audit trail, execute:

```python
show_audit("CLM-003")
```

Replace `CLM-003` with another claim ID to inspect its evidence.

---

## 14. Structured JSON Output

The final notebook cell generates a JSON array containing one result object for each sample claim.

Each result includes:

```json
{
  "claim_id": "CLM-001",
  "decision": "APPROVE",
  "approved_amount": 1110.0,
  "deducted_amount": 0.0,
  "missing_docs": [],
  "policy_refs": [
    "POL-APR-02",
    "POL-CAT-01",
    "POL-RCT-01"
  ],
  "confidence": 0.98,
  "explanation": "All items are eligible, required receipts are present, expenses are within applicable limits, and the claim is within the agent's approval authority.",
  "tools_used": [
    "policy_lookup",
    "receipt_completeness_check",
    "per_diem_limit_checker",
    "duplicate_claim_detector",
    "approval_threshold_checker",
    "submission_date_validator"
  ]
}
```

The actual notebook produces the complete JSON array for all five claims.

---

## 15. Optional MCP Server Integration

The project also includes an optional MCP server implementation in:

```text
mcp_server.py
```

The MCP server exposes the reimbursement tools for integration with compatible MCP clients.

### Install MCP SDK

The current server implementation uses the FastMCP v1 API.

Install a compatible SDK version:

```powershell
python -m pip install "mcp<2"
```

### Run the MCP Server

Activate the project environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start the server:

```powershell
python mcp_server.py
```

The server is configured for MCP stdio communication. It should be launched by an MCP-compatible client configured to use this script.

**Note:** MCP server execution is separate from running the main Jupyter notebook. MCP is not required for the notebook's normal claim evaluation workflow.

---

## 16. Troubleshooting

### Issue 1: Python is not recognized

Verify Python installation:

```powershell
python --version
```

If unavailable, install Python and enable Add Python to PATH.

### Issue 2: Virtual environment activation fails

Execute:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Issue 3: ModuleNotFoundError

Install dependencies again:

```powershell
python -m pip install -r requirements.txt
```

Ensure the selected Jupyter kernel uses `.venv`.

### Issue 4: Ollama command not recognized

Verify that Ollama is installed and its executable directory is included in Windows PATH.

Close and reopen the terminal after updating PATH.

Verify:

```powershell
ollama --version
```

### Issue 5: No models are available

Download the model:

```powershell
ollama pull llama3.1:8b
```

Verify:

```powershell
ollama list
```

### Issue 6: Ollama API connection failed

Check:

```powershell
Invoke-RestMethod -Uri "http://localhost:11434/api/tags"
```

Ensure the Ollama application is running.

### Issue 7: MCP FastMCP import error

The existing MCP server uses the v1 FastMCP import.

Install a compatible SDK:

```powershell
python -m pip uninstall mcp -y
```

```powershell
python -m pip install "mcp<2"
```

Verify:

```powershell
python -c "from mcp.server.fastmcp import FastMCP; print('FastMCP working')"
```

---

## 17. Design Notes and Key Decisions

### Deterministic Decision Engine

The Python policy engine is authoritative for monetary calculations and final reimbursement decisions.

This prevents unconstrained LLM responses from independently approving or rejecting claims.

### Optional Local LLM

Ollama demonstrates local LLM-based tool planning.

The solution does not require Ollama to be available to execute the policy evaluation workflow.

### Deterministic Fallback

If the LLM is unavailable or returns invalid output, the deterministic planner selects the predefined tools.

This maintains consistent policy checks.

### Manual Review

Uncertain or exceptional claims are routed to human review rather than forcing an approval or rejection.

Examples include:

- Business-class airfare requiring exception verification.
- Missing mandatory receipts.
- Claims exceeding the agent's approval authority.

### Confidence Score

The confidence value is a rule-engine indicator and is not a statistically calibrated probability.

---

## 18. Assumptions and Limitations

- The solution uses the five sample claims from the assessment.
- Receipt validation uses the metadata provided in the claim input; it does not perform receipt OCR.
- Duplicate detection checks the supplied claim batch and does not query a historical database.
- The submission window is measured from the trip end date to the submitted date.
- Per-diem calculations use the supplied `days` and `nights` values.
- Manual-review amounts remain pending until human verification.
- The solution is a prototype and is not a production-grade reimbursement platform.

### Future Improvements - we can adding more feature to make it better

- Receipt OCR and document extraction.
- Persistent duplicate claim detection.
- Human review and approval workflow.
- Policy version management.
- Persistent audit logging.
- LLM tool-selection evaluation.
- Authentication and role-based access control.
- Integration with enterprise expense management systems.


---

## 20. Quick Start — Windows

For an existing project with `.venv` already created:

```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
python -m pip install -r requirements.txt

# Install and register Jupyter kernel
python -m pip install ipykernel

python -m ipykernel install --user --name travel-reimbursement --display-name "Python (Travel Reimbursement)"

# Optional: Configure Ollama
$env:OLLAMA_BASE_URL="http://localhost:11434"
$env:OLLAMA_MODEL="llama3.1:8b"

# Open project in VS Code
code .
```

Then:

1. Open `sanjaypatel.ipynb`.
2. Select the `Python (Travel Reimbursement)` kernel.
3. Verify Ollama connectivity if using the local LLM.
4. Click **Run All**.
5. Review the dashboard, audit trail, and final JSON results.

---

## Conclusion

The Travel Reimbursement Approval Agent demonstrates a practical AI-assisted workflow combining local LLM-based tool planning, policy-grounded validation, deterministic decision-making, structured outputs, and auditability.

The implementation prioritizes business correctness, explainability, fallback reliability, and human review for uncertain cases.

**Primary execution entry point:** `sanjaypatel.ipynb`

**Optional local LLM:** Ollama with `llama3.1:8b`

**Optional tool integration:** MCP server using FastMCP.
