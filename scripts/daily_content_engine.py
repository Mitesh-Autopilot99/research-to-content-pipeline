"""
daily_content_engine.py
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Main orchestrator for the research-to-content pipeline.

Flow:
  1. Load config and notebook IDs
  2. Query each NotebookLM notebook
  3. Run Skill 1: Insight Engine
  4. Run Skill 2: Content Architect
  5. Run Skill 3: Post Writer
  6. Save output to CSV

Usage:
  python scripts/daily_content_engine.py

Requirements:
  - config/notebook_ids.json populated with your notebook IDs
  - config/content_engine.json configured for your platform/voice
  - config/queries.json with your research questions
  - ANTHROPIC_API_KEY or OPENAI_API_KEY set as environment variable
  - notebooklm-py authenticated (run verify_research.py first)
"""

import json
import csv
import os
import sys
from datetime import datetime
from pathlib import Path

# ── Path setup ────────────────────────────────────────────────────────────────
ROOT = Path(__file__).parent.parent
CONFIG_DIR = ROOT / "config"
SKILLS_DIR = ROOT / "skills"
OUTPUT_DIR = ROOT / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# ── Load configs ───────────────────────────────────────────────────────────────
def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

config     = load_json(CONFIG_DIR / "content_engine.json")
notebooks  = load_json(CONFIG_DIR / "notebook_ids.json")["notebooks"]
queries    = load_json(CONFIG_DIR / "queries.json")

# ── Load skill prompts ─────────────────────────────────────────────────────────
def load_skill(filename):
    with open(SKILLS_DIR / filename, "r", encoding="utf-8") as f:
        return f.read()

skill_1 = load_skill("skill_1_insight_engine.md")
skill_2 = load_skill("skill_2_content_architect.md")
skill_3 = load_skill("skill_3_post_writer.md")

# ── NotebookLM query ───────────────────────────────────────────────────────────
def query_notebooklm(notebook_key, question):
    """
    Query a NotebookLM notebook using notebooklm-py.
    Returns the response text or an error string.
    """
    try:
        from notebooklm import NotebookLM
        notebook_id = notebooks[notebook_key]["id"]
        if notebook_id == "YOUR_NOTEBOOK_ID_HERE":
            return f"[SKIPPED — no notebook ID configured for '{notebook_key}']"

        client = NotebookLM()
        response = client.query(notebook_id=notebook_id, query=question)
        return response.text if hasattr(response, "text") else str(response)

    except ImportError:
        return "[ERROR] notebooklm-py not installed. Run: pip install notebooklm-py"
    except Exception as e:
        return f"[ERROR querying {notebook_key}]: {str(e)}"

# ── AI completion ──────────────────────────────────────────────────────────────
def call_ai(system_prompt, user_content):
    """
    Call the configured AI provider (Anthropic or OpenAI).
    Returns the response text.
    """
    provider = config["ai"]["provider"]
    model    = config["ai"]["model"]
    temp     = config["ai"].get("temperature", 0.8)

    if provider == "anthropic":
        try:
            import anthropic
            client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
            message = client.messages.create(
                model=model,
                max_tokens=4096,
                temperature=temp,
                system=system_prompt,
                messages=[{"role": "user", "content": user_content}]
            )
            return message.content[0].text
        except Exception as e:
            return f"[AI ERROR — Anthropic]: {str(e)}"

    elif provider == "openai":
        try:
            import openai
            client = openai.OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
            response = client.chat.completions.create(
                model=model,
                temperature=temp,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user",   "content": user_content}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"[AI ERROR — OpenAI]: {str(e)}"

    else:
        return f"[CONFIG ERROR] Unknown AI provider: {provider}"

# ── Step 1: Gather research ────────────────────────────────────────────────────
def gather_research():
    print("\n📚 Step 1: Querying NotebookLM notebooks...")
    research = {}
    for notebook_key, question_list in queries.items():
        if notebook_key.startswith("_"):
            continue
        print(f"  → {notebook_key}")
        responses = []
        for question in question_list[:2]:  # Use first 2 queries per notebook per run
            answer = query_notebooklm(notebook_key, question)
            responses.append({"question": question, "answer": answer})
            print(f"    ✓ {question[:60]}...")
        research[notebook_key] = responses
    return research

# ── Step 2: Run Skill 1 ────────────────────────────────────────────────────────
def run_skill_1(research):
    print("\n🔍 Step 2: Running Skill 1 — Insight Engine...")
    research_text = json.dumps(research, indent=2)
    user_content = f"""
Here is the raw research from NotebookLM queries across all notebooks:

{research_text}

Apply the Insight Engine skill to extract the best content-ready insights.
"""
    result = call_ai(skill_1, user_content)
    print("  ✓ Insights extracted.")
    return result

# ── Step 3: Run Skill 2 ────────────────────────────────────────────────────────
def run_skill_2(insights):
    print("\n🏗️  Step 3: Running Skill 2 — Content Architect...")
    platform_config = json.dumps(config, indent=2)
    user_content = f"""
Here are the extracted insights from Skill 1:

{insights}

Platform and voice configuration:
{platform_config}

Apply the Content Architect skill to produce a content blueprint.
"""
    result = call_ai(skill_2, user_content)
    print("  ✓ Content blueprint created.")
    return result

# ── Step 4: Run Skill 3 ────────────────────────────────────────────────────────
def run_skill_3(blueprint, insights):
    print("\n✍️  Step 4: Running Skill 3 — Post Writer...")
    platform_config = json.dumps(config, indent=2)
    user_content = f"""
Content blueprint from Skill 2:

{blueprint}

Supporting insights from Skill 1 (for reference):

{insights}

Platform and voice configuration:
{platform_config}

Apply the Post Writer skill to write two complete versions of the post.
"""
    result = call_ai(skill_3, user_content)
    print("  ✓ Two post versions written.")
    return result

# ── Step 5: Save output ────────────────────────────────────────────────────────
def save_output(research, insights, blueprint, posts):
    today = datetime.now().strftime("%Y-%m-%d")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    filename = OUTPUT_DIR / f"{today}_posts.csv"

    file_exists = filename.exists()
    with open(filename, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "timestamp", "date", "status",
            "insights_summary", "blueprint_summary", "posts_output"
        ])
        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "timestamp":         timestamp,
            "date":              today,
            "status":            "draft",
            "insights_summary":  insights[:500] + "..." if len(insights) > 500 else insights,
            "blueprint_summary": blueprint[:500] + "..." if len(blueprint) > 500 else blueprint,
            "posts_output":      posts
        })

    # Also save a clean text file for easy reading
    text_file = OUTPUT_DIR / f"{today}_posts.txt"
    with open(text_file, "a", encoding="utf-8") as f:
        f.write(f"\n{'='*60}\n")
        f.write(f"Generated: {timestamp}\n")
        f.write(f"{'='*60}\n\n")
        f.write("INSIGHTS:\n")
        f.write(insights + "\n\n")
        f.write("BLUEPRINT:\n")
        f.write(blueprint + "\n\n")
        f.write("POSTS:\n")
        f.write(posts + "\n\n")

    print(f"\n💾 Output saved:")
    print(f"   CSV:  {filename}")
    print(f"   Text: {text_file}")
    return filename

# ── Main ───────────────────────────────────────────────────────────────────────
def main():
    print("━" * 60)
    print("  research-to-content-pipeline")
    print(f"  {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("━" * 60)

    try:
        research  = gather_research()
        insights  = run_skill_1(research)
        blueprint = run_skill_2(insights)
        posts     = run_skill_3(blueprint, insights)
        output    = save_output(research, insights, blueprint, posts)

        print("\n" + "━" * 60)
        print("  ✅ Pipeline complete.")
        print(f"  Review your content in: output/")
        print("━" * 60 + "\n")

    except KeyboardInterrupt:
        print("\n[Interrupted by user]")
        sys.exit(0)
    except Exception as e:
        print(f"\n[PIPELINE ERROR]: {str(e)}")
        raise

if __name__ == "__main__":
    main()
