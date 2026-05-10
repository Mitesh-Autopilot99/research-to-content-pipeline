"""
verify_research.py
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Test your NotebookLM connections and config before running the full pipeline.

Usage:
  python scripts/verify_research.py

What this checks:
  - notebook_ids.json is populated (no placeholder IDs)
  - notebooklm-py is installed and can connect
  - Each configured notebook returns a substantive response
  - AI provider credentials are working
"""

import json
import os
from pathlib import Path

ROOT      = Path(__file__).parent.parent
CONFIG    = ROOT / "config"

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def check_config():
    print("\n📋 Checking config files...")
    issues = []

    # Check notebook IDs
    notebooks = load_json(CONFIG / "notebook_ids.json")["notebooks"]
    for key, nb in notebooks.items():
        if nb["id"] == "YOUR_NOTEBOOK_ID_HERE":
            issues.append(f"  ⚠️  Notebook '{key}' has no ID set in notebook_ids.json")
        else:
            print(f"  ✓ {key}: {nb['id'][:20]}...")

    # Check AI config
    engine = load_json(CONFIG / "content_engine.json")
    provider = engine["ai"]["provider"]
    if provider == "anthropic" and not os.environ.get("ANTHROPIC_API_KEY"):
        issues.append("  ⚠️  ANTHROPIC_API_KEY environment variable not set")
    elif provider == "openai" and not os.environ.get("OPENAI_API_KEY"):
        issues.append("  ⚠️  OPENAI_API_KEY environment variable not set")
    else:
        print(f"  ✓ AI provider: {provider} ({engine['ai']['model']})")

    if issues:
        print("\n⚠️  Config issues found:")
        for issue in issues:
            print(issue)
        return False
    return True

def check_notebooklm():
    print("\n🔌 Checking NotebookLM connection...")
    try:
        from notebooklm import NotebookLM
        print("  ✓ notebooklm-py imported successfully")
    except ImportError:
        print("  ✗ notebooklm-py not installed")
        print("    Run: pip install notebooklm-py && playwright install chromium")
        return False

    notebooks = load_json(CONFIG / "notebook_ids.json")["notebooks"]
    queries   = load_json(CONFIG / "queries.json")
    client    = NotebookLM()

    all_ok = True
    for key, nb in notebooks.items():
        if nb["id"] == "YOUR_NOTEBOOK_ID_HERE":
            print(f"  ⟳ {key}: skipped (no ID configured)")
            continue
        try:
            question = queries.get(key, ["Tell me about the main topics in this notebook."])[0]
            response = client.query(notebook_id=nb["id"], query=question)
            text = response.text if hasattr(response, "text") else str(response)
            word_count = len(text.split())
            if word_count < 20:
                print(f"  ⚠️  {key}: response too short ({word_count} words) — check notebook content")
                all_ok = False
            else:
                print(f"  ✓ {key}: {word_count} words returned")
        except Exception as e:
            print(f"  ✗ {key}: {str(e)}")
            all_ok = False

    return all_ok

def check_ai():
    print("\n🤖 Checking AI connection...")
    engine   = load_json(CONFIG / "content_engine.json")
    provider = engine["ai"]["provider"]
    model    = engine["ai"]["model"]
    test_msg = "Reply with exactly: 'AI connection OK'"

    if provider == "anthropic":
        try:
            import anthropic
            client   = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
            response = client.messages.create(
                model=model, max_tokens=20,
                messages=[{"role": "user", "content": test_msg}]
            )
            print(f"  ✓ Anthropic ({model}): {response.content[0].text.strip()}")
            return True
        except Exception as e:
            print(f"  ✗ Anthropic error: {str(e)}")
            return False

    elif provider == "openai":
        try:
            import openai
            client   = openai.OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
            response = client.chat.completions.create(
                model=model, max_tokens=20,
                messages=[{"role": "user", "content": test_msg}]
            )
            print(f"  ✓ OpenAI ({model}): {response.choices[0].message.content.strip()}")
            return True
        except Exception as e:
            print(f"  ✗ OpenAI error: {str(e)}")
            return False

def main():
    print("━" * 50)
    print("  research-to-content-pipeline — verification")
    print("━" * 50)

    config_ok = check_config()
    nlm_ok    = check_notebooklm()
    ai_ok     = check_ai()

    print("\n" + "━" * 50)
    if config_ok and nlm_ok and ai_ok:
        print("  ✅ All checks passed. Ready to run the pipeline.")
        print("     python scripts/daily_content_engine.py")
    else:
        print("  ⚠️  Some checks failed. Fix the issues above before running.")
    print("━" * 50 + "\n")

if __name__ == "__main__":
    main()
