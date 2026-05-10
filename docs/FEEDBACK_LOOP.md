# The Feedback Loop

The pipeline gets better over time — but only if you feed it what's working.

---

## How it works

```
Week 1: Pipeline runs → posts generated → you review + publish
Week 2: You note what performed well → write a feedback file
Week 2 end: Run upload_feedback.py → feedback enters NotebookLM
Week 3: Pipeline runs → skills query the updated Voice & Tone notebook → better output
```

---

## Weekly feedback file

Once a week, create a markdown file in `feedback/pending_upload/` named:
```
YYYY-MM-DD_feedback.md
```

Use this template:

```markdown
# Weekly Content Feedback — [DATE]

## Posts that performed well

### Post: [brief title or hook]
- Platform: [where posted]
- Engagement: [likes / comments / shares / impressions]
- Why it worked (your analysis):
- Key phrases or ideas that resonated:

[Repeat for each strong post]

---

## Posts that underperformed

### Post: [brief title or hook]
- Platform: [where posted]
- Engagement: [metrics]
- Why it didn't land (your analysis):
- What you'd change:

---

## Voice observations

Things that felt most natural / authentic this week:

Things that felt off / too AI-generated:

---

## Audience signals

Comments, DMs, or replies that tell you something important about your audience:

---

## Rules to reinforce

Things the pipeline should do more of:

Things the pipeline should never do:

---

## Experiments to try next week

```

---

## What to include over time

The more specific the feedback, the more the system learns. Over weeks, your Voice & Tone notebook becomes a rich record of:

- Which hooks your audience responds to
- Which topics generate conversation vs passive consumption
- What your authentic voice sounds like vs what feels forced
- Platform-specific patterns (what works Monday vs Friday, short vs long, etc.)

---

## Uploading feedback

```bash
python scripts/upload_feedback.py
```

This reads everything in `feedback/pending_upload/`, uploads each file to your Voice & Tone notebook in NotebookLM, and moves processed files to `feedback/processed/`.

Run this before your next pipeline run so the new context is available.

---

## Configuring the feedback target notebook

By default, feedback uploads to the `voice_and_tone` notebook. To change this, add to `config/content_engine.json`:

```json
"feedback_notebook": "topic_research"
```

You can also upload feedback to multiple notebooks by running the script multiple times with different target notebooks (edit the config between runs), or by modifying `upload_feedback.py` to support multiple targets.

---

## What not to include

- Raw engagement numbers without interpretation (numbers alone teach nothing)
- Feedback that contradicts your core voice without a reason
- Complaints about style that are really just preferences of the day

The goal is to build a compounding record of what *your* audience genuinely responds to — not to chase trends.
