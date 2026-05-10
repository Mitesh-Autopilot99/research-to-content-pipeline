# Setup Guide

This guide walks you through setting up the research-to-content pipeline from scratch.

---

## Prerequisites

- Python 3.9 or higher
- A Google account with access to [NotebookLM](https://notebooklm.google.com/)
- At least one populated NotebookLM notebook (with real source documents)
- An Anthropic API key (Claude) or OpenAI API key

---

## Step 1: Clone and install

```bash
git clone https://github.com/YOUR_USERNAME/research-to-content-pipeline.git
cd research-to-content-pipeline
pip install -r requirements.txt
playwright install chromium
```

---

## Step 2: Authenticate with NotebookLM

NotebookLM uses your Google account. The first time you run anything, a browser window will open for you to log in.

```bash
python -c "from notebooklm import NotebookLM; NotebookLM()"
```

Follow the browser prompts to authenticate. Your session will be saved locally.

---

## Step 3: Get your notebook IDs

1. Open [NotebookLM](https://notebooklm.google.com/)
2. Open a notebook
3. Copy the ID from the URL: `notebooklm.google.com/notebooklm?project=YOUR_ID_HERE`

Edit `config/notebook_ids.json` and replace `YOUR_NOTEBOOK_ID_HERE` with your actual IDs.

You need at least one notebook. The four-notebook structure (audience, platform, voice, topic) is recommended but not required — you can consolidate into fewer notebooks and adjust `config/queries.json` accordingly.

---

## Step 4: Configure your platform and voice

Edit `config/content_engine.json`:

- Set `platform.name` to your target platform (LinkedIn, X, Substack, etc.)
- Set `platform.post_format` (single_post, thread, newsletter_section, etc.)
- Set `platform.max_length_chars` to match your platform's limits
- Set `voice.style_descriptor` to describe your desired writing voice
- Set `voice.avoid` to list patterns you never want in your content
- Set `ai.provider` to `anthropic` or `openai`
- Set `ai.model` to your preferred model

---

## Step 5: Set your API key

**Anthropic:**
```bash
# Windows (PowerShell)
$env:ANTHROPIC_API_KEY = "sk-ant-..."

# Mac/Linux
export ANTHROPIC_API_KEY="sk-ant-..."
```

**OpenAI:**
```bash
# Windows (PowerShell)
$env:OPENAI_API_KEY = "sk-..."

# Mac/Linux
export OPENAI_API_KEY="sk-..."
```

To make this permanent, add the export to your shell profile (`.bashrc`, `.zshrc`) or Windows environment variables.

---

## Step 6: Verify your setup

```bash
python scripts/verify_research.py
```

This checks your notebook connections, queries, and AI credentials. Fix any issues it reports before continuing.

---

## Step 7: Run the pipeline

```bash
python scripts/daily_content_engine.py
```

Output appears in `output/YYYY-MM-DD_posts.csv` and `output/YYYY-MM-DD_posts.txt`.

---

## Automation

### Windows automation

1. Open **Task Scheduler** (search in Start menu)
2. Click **Create Basic Task**
3. Name it: `research-to-content-pipeline`
4. Trigger: **Daily** at your preferred time (e.g. 08:30)
5. Action: **Start a program**
   - Program: `python`
   - Arguments: `scripts\daily_content_engine.py`
   - Start in: `C:\path\to\research-to-content-pipeline`
6. Finish and enable

To set the API key for Task Scheduler (it doesn't inherit your shell environment):
- Add it to **System Environment Variables** via Control Panel → System → Advanced → Environment Variables

---

### macOS / Linux automation

Add to your crontab:

```bash
crontab -e
```

Add this line (adjust the path and time):

```
30 8 * * * cd /path/to/research-to-content-pipeline && /usr/bin/python3 scripts/daily_content_engine.py >> logs/cron.log 2>&1
```

This runs at 08:30 every day and logs output to `logs/cron.log`.

Create the logs directory first:
```bash
mkdir -p logs
```

To verify it's registered:
```bash
crontab -l
```

---

## Troubleshooting

**NotebookLM auth fails:**
Re-run the auth step and make sure you're logged into the correct Google account in the browser that opens.

**Notebook returns empty responses:**
Make sure your notebooks contain actual source documents (PDFs, articles, Google Docs). Empty notebooks return nothing.

**AI errors:**
Check your API key is correctly set and has available credits.

**Output looks generic:**
Improve your Voice & Tone notebook with better reference material — more of your own writing, or examples you admire. Also tighten `voice.style_descriptor` in config.
