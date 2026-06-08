# research-to-content-pipeline

> Turn your NotebookLM research into polished, platform-ready content — automatically.

**Any topic. Any platform. Any voice.**

This is a general-purpose, open-source pipeline that connects [NotebookLM](https://notebooklm.google.com/) to an AI content generation engine. You bring your research notebooks; the pipeline turns them into publish-ready posts, threads, newsletters, or any content format you choose — in your voice, for your audience, on your schedule.

---

## What this does

```
NotebookLM notebooks  →  Research queries  →  Skill 1: Insights  →  Skill 2: Architecture  →  Skill 3: Writing  →  Final content (2 versions)
```

1. **Queries your NotebookLM notebooks** to extract grounded, source-backed insights
2. **Runs three modular AI skills** in sequence: insight extraction → content architecture → post writing
3. **Outputs two versions** of each piece of content for easy A/B review
4. **Logs everything** to CSV for tracking, editing, and feedback
5. **Feeds performance data back** into NotebookLM so the system improves weekly

---

## Who this is for

| You are... | You want to... | You'd use this for... |
|---|---|---|
| A solopreneur or founder | Build an audience on LinkedIn, X, Substack | Product insights → weekly posts |
| A researcher or academic | Communicate findings clearly | Papers → accessible public content |
| A content creator | Stay consistent without burnout | Notes → polished drafts |
| A developer or builder | Automate your content ops | Research → scheduled posts |
| A marketer | Produce on-brand content at scale | Audience research → campaign copy |

---

## Pipeline architecture

```
┌─────────────────────────────────────────────────────────┐
│                    YOUR NOTEBOOKLM                       │
│  Notebook A: Audience Research                           │
│  Notebook B: Platform / Channel Research                 │
│  Notebook C: Voice & Tone Reference                      │
│  Notebook D: Topic / Market Data                         │
└─────────────────┬───────────────────────────────────────┘
                  │  notebooklm-py queries
                  ▼
┌─────────────────────────────────────────────────────────┐
│              SKILL 1: INSIGHT ENGINE                     │
│  Extracts key insights, tensions, data points, quotes    │
└─────────────────┬───────────────────────────────────────┘
                  ▼
┌─────────────────────────────────────────────────────────┐
│           SKILL 2: CONTENT ARCHITECT                     │
│  Selects the best insight, maps to content format,       │
│  chooses hook strategy and narrative structure           │
└─────────────────┬───────────────────────────────────────┘
                  ▼
┌─────────────────────────────────────────────────────────┐
│             SKILL 3: POST WRITER                         │
│  Writes two full versions in your configured voice       │
└─────────────────┬───────────────────────────────────────┘
                  ▼
┌─────────────────────────────────────────────────────────┐
│                   OUTPUT + REVIEW                        │
│  output/YYYY-MM-DD_posts.csv  →  edit → publish         │
│  feedback/pending_upload/  →  back into NotebookLM       │
└─────────────────────────────────────────────────────────┘
```

---

## Folder structure

```
research-to-content-pipeline/
├── README.md
├── requirements.txt
│
├── config/
│   ├── notebook_ids.json          # Your NotebookLM notebook IDs
│   ├── content_engine.json        # Platform, format, tone settings
│   └── queries.json               # Research queries per notebook
│
├── scripts/
│   ├── daily_content_engine.py    # Main orchestrator — run this
│   ├── verify_research.py         # Test your notebook connections
│   └── upload_feedback.py         # Upload feedback back to NotebookLM
│
├── skills/
│   ├── skill_1_insight_engine.md  # Prompt: extract insights from research
│   ├── skill_2_content_architect.md # Prompt: plan the content piece
│   └── skill_3_post_writer.md     # Prompt: write the final content
│
├── feedback/
│   └── pending_upload/            # Drop weekly feedback files here
│
├── output/                        # Generated content lands here (CSV)
│
└── docs/
    ├── SETUP.md                   # Full setup walkthrough
    ├── CUSTOMIZATION.md           # How to adapt to your topic/platform
    └── FEEDBACK_LOOP.md           # How the improvement cycle works
```

---

## Quick start

### 1. Clone the repo
```bash
git clone https://github.com/Mitesh-Autopilot99/research-to-content-pipeline.git
cd research-to-content-pipeline
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

### 3. Configure your notebooks
Edit `config/notebook_ids.json` with your NotebookLM notebook IDs.
Edit `config/content_engine.json` to set your platform, format, and tone.
Edit `config/queries.json` to define your research questions.

### 4. Verify your setup
```bash
python scripts/verify_research.py
```

### 5. Run the pipeline
```bash
python scripts/daily_content_engine.py
```

Check `output/` for your generated content.

> **Full setup guide:** [docs/SETUP.md](docs/SETUP.md)

---

## Automation (optional)

Run the pipeline on a schedule so content appears in your output folder every morning.

**Windows (Task Scheduler):** See [docs/SETUP.md#windows-automation](docs/SETUP.md#windows-automation)

**Mac/Linux (cron):** See [docs/SETUP.md#macos-linux-automation](docs/SETUP.md#macos-linux-automation)

---

## Customization

The three skills and config files are designed to be fully swapped out for your use case:

- **Change the platform** → edit `content_engine.json` and `skill_3_post_writer.md`
- **Change the audience** → update your NotebookLM notebooks + `queries.json`
- **Change the voice** → update `skill_3_post_writer.md` and your Voice & Tone notebook
- **Change the format** → configure post length, structure, and CTA style in the skill files

See [docs/CUSTOMIZATION.md](docs/CUSTOMIZATION.md) for a step-by-step guide.

---

## The feedback loop

Every week, drop a markdown file summarising what content performed well (and what didn't) into `feedback/pending_upload/`. Run `upload_feedback.py` to push it into your NotebookLM Voice & Tone notebook. The next run will incorporate this learning automatically.

See [docs/FEEDBACK_LOOP.md](docs/FEEDBACK_LOOP.md) for details.

---

## Requirements

- Python 3.9+
- A Google account with access to [NotebookLM](https://notebooklm.google.com/)
- [`notebooklm-py`](https://github.com/kennethjiang/notebooklm-py) installed and authenticated
- An Anthropic API key (Claude) or OpenAI API key (GPT-4) — configurable

---

## License

MIT — use it, adapt it, build on it.

---

## Contributing

PRs welcome. If you adapt this for a new platform, topic domain, or language — share it. Open an issue to discuss ideas.

---

*Built on top of [notebooklm-py](https://github.com/kennethjiang/notebooklm-py) and the Anthropic Claude API.*
