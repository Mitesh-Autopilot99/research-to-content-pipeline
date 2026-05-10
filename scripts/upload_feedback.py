"""
upload_feedback.py
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Upload weekly performance feedback into NotebookLM
so future pipeline runs learn from what worked.

Usage:
  python scripts/upload_feedback.py

How it works:
  1. Scans feedback/pending_upload/ for .md or .txt files
  2. Uploads each file to your configured feedback notebook
     (defaults to 'voice_and_tone' — change in content_engine.json)
  3. Moves processed files to feedback/processed/

Feedback file format (create these weekly):
  Name: YYYY-MM-DD_feedback.md
  Content: See docs/FEEDBACK_LOOP.md for the template
"""

import json
import shutil
from pathlib import Path
from datetime import datetime

ROOT          = Path(__file__).parent.parent
CONFIG        = ROOT / "config"
PENDING_DIR   = ROOT / "feedback" / "pending_upload"
PROCESSED_DIR = ROOT / "feedback" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def upload_to_notebooklm(notebook_id, file_path):
    """
    Upload a file as a source to a NotebookLM notebook.
    """
    try:
        from notebooklm import NotebookLM
        client  = NotebookLM()
        content = file_path.read_text(encoding="utf-8")

        # notebooklm-py source upload — adapt to actual API method as needed
        result = client.add_source(
            notebook_id=notebook_id,
            content=content,
            title=file_path.name
        )
        return True, str(result)
    except ImportError:
        return False, "notebooklm-py not installed"
    except Exception as e:
        return False, str(e)

def main():
    print("━" * 50)
    print("  Feedback uploader")
    print(f"  {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("━" * 50)

    notebooks = load_json(CONFIG / "notebook_ids.json")["notebooks"]
    engine    = load_json(CONFIG / "content_engine.json")

    # Target notebook for feedback (default: voice_and_tone)
    target_key = engine.get("feedback_notebook", "voice_and_tone")
    notebook_id = notebooks.get(target_key, {}).get("id")

    if not notebook_id or notebook_id == "YOUR_NOTEBOOK_ID_HERE":
        print(f"\n⚠️  No valid notebook ID for '{target_key}'. Check notebook_ids.json.")
        return

    print(f"\n📬 Target notebook: {target_key} ({notebook_id[:20]}...)")

    pending_files = list(PENDING_DIR.glob("*.md")) + list(PENDING_DIR.glob("*.txt"))

    if not pending_files:
        print("\n  No files found in feedback/pending_upload/")
        print("  Add .md or .txt feedback files there first.")
        return

    print(f"\n  Found {len(pending_files)} file(s) to upload:\n")

    for file_path in pending_files:
        print(f"  → {file_path.name}")
        ok, msg = upload_to_notebooklm(notebook_id, file_path)
        if ok:
            dest = PROCESSED_DIR / file_path.name
            shutil.move(str(file_path), str(dest))
            print(f"    ✓ Uploaded and moved to feedback/processed/")
        else:
            print(f"    ✗ Failed: {msg}")

    print("\n" + "━" * 50)
    print("  Feedback upload complete.")
    print("━" * 50 + "\n")

if __name__ == "__main__":
    main()
