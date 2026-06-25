# AI Agent Analyst

Analyze trends, topics, and issues in Google Play Store reviews using LLM-powered pipeline. Scrapes reviews, extracts main user concerns, and generates clear, actionable reports.

---

## 🚀 How to Use

### 1. Clone the repository
```bash
git clone https://github.com/abhiteshbhardwaj9319/agentic_ai_analyst.git
cd agentic_ai_analyst
```

### 2. Install requirements (Python 3.10+ required)
```bash 
# Install uv (see https://docs.astral.sh/uv/)
pip install uv

# Create and activate Conda env
conda create -n review_analyst python=3.10 -y
conda activate review_analyst

# Install dependencies with uv
uv pip install -r requirements.txt
```

### 3. Configure your API keys
Open `config/llm_config.yaml` and add your keys under `api_keys` (Gemini recommended):
```yaml
api_keys:
  gemini: "YOUR_GEMINI_API_KEY"
  openai: "YOUR_OPENAI_API_KEY"
```

### 4. (Optional) Adjust configuration
- `config/config.yaml` — control scraping, batching, output window, validation, start date, etc.
- `config/llm_config.yaml` — change LLM provider/model or prompt engineering (advanced use only)

### 5. Start the backend server
```bash
python -m uvicorn backend.main:app --reload
```
By default, the web UI is available at http://localhost:8000

### 6. Use the web app
- Open your browser to http://localhost:8000
- Enter a Play Store **package ID** (e.g., `com.swiggy.android`) or full Play Store link
- (Optional) Select a target date
- Click "Start Analysis"

### 7. Download the reports
- After a short wait, you'll get topic/extracted issue stats, and links to:
  - **Markdown Report** (summary, topics, insights)
  - **HTML Report** (table and visual summary)

---

## ⚙️ Configuration
- **API Keys required:** valid Gemini or OpenAI key is necessary for LLM analysis
- **Start date:** change in `config/config.yaml` to adjust analysis window
- **Batch sizes & output:** tune scraping speed, analysis batching, and output window in your config files as needed

---

## ❓ Troubleshooting
- Check errors in the web UI. If analysis fails, see `app.log` for backend details
- Ensure you have a working/active API key in `config/llm_config.yaml`
- If server doesn't start, check Python version (`python --version` should show 3.10+)

---

## 🛠️ What this app does
- Scrapes and validates Google Play reviews for a given app
- Extracts and consolidates topics/issues using LLM (high recall)
- Analyzes recent trends over a rolling date window
- Generates clear, downloadable Markdown and HTML reports
- Requires no manual batch data prep or cleaning: just run and analyze!

---
 
