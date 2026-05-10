# Customisation Guide

This pipeline is deliberately topic-agnostic. Here's how to adapt every layer to your specific use case.

---

## Changing the platform

Edit `config/content_engine.json`:

```json
"platform": {
  "name": "X / Twitter",
  "post_format": "thread",
  "max_length_chars": 280,
  "include_hashtags": false,
  "include_cta": true
}
```

Then update `skills/skill_3_post_writer.md` to reference thread-specific structure (numbered tweets, logical breaks, etc.).

**Platform-specific tips:**

| Platform | Format | Length | Notes |
|---|---|---|---|
| LinkedIn | single_post | 1,500–3,000 chars | Line breaks matter; no mid-post hashtags |
| X / Twitter | thread | 280 per tweet | Number tweets; strong opener is critical |
| Substack | newsletter_section | Unlimited | Needs intro/outro; can be more discursive |
| Instagram | caption | ~2,200 chars | Hook must work without seeing the image |
| Threads | single_post | 500 chars | Very conversational; short wins |
| Blog | long_form | 800–2,000 words | Needs headings, intro, conclusion |

---

## Changing the topic / audience

The topic is entirely determined by what's in your NotebookLM notebooks. To pivot:

1. Create new notebooks in NotebookLM for your new topic
2. Add source documents: articles, PDFs, research papers, interviews, transcripts
3. Update `config/notebook_ids.json` with the new IDs
4. Update `config/queries.json` to ask questions relevant to your new domain
5. Run `verify_research.py` to confirm substantive responses

**Example notebook setups by use case:**

| Use case | Audience notebook | Platform notebook | Topic notebook |
|---|---|---|---|
| Indie hacker / SaaS | ICP research, founder forums | X/Twitter creator research | Product category research |
| Climate writer | General public interest data | Substack audience research | Climate science papers |
| Fitness creator | Amateur athlete pain points | Instagram / YouTube research | Sports science studies |
| B2B marketer | Buyer persona research | LinkedIn content research | Industry trend reports |

---

## Changing the voice

Two places control voice:

**1. `config/content_engine.json` — quick settings:**
```json
"voice": {
  "style_descriptor": "Blunt, evidence-first, no hype. Like a smart friend who's done the research.",
  "pov": "first_person",
  "use_storytelling": false,
  "avoid": ["buzzwords", "listicles", "vague claims", "inspirational fluff"]
}
```

**2. Your Voice & Tone notebook in NotebookLM:**
Add to it:
- Your 5–10 best-performing past posts
- 3–5 examples of writing you admire
- Notes on what your audience has responded to
- Explicit rules (e.g. "never use the word 'journey'")

The richer this notebook, the more distinctive the output.

---

## Changing the content format

Edit `skills/skill_3_post_writer.md` to change what the Post Writer produces.

Examples of format-specific instructions to add:

**For threads:**
```
Format each version as a numbered thread.
Tweet 1: Hook only (max 240 chars).
Tweets 2–6: One idea per tweet, max 240 chars each.
Tweet 7: CTA.
```

**For newsletters:**
```
Format as a newsletter section: short intro paragraph,
then 3 insight blocks, each with a bolded header and 2–3 sentences.
End with a question for the reader.
```

**For carousels:**
```
Format as a 7-slide carousel script.
Slide 1: Hook headline only.
Slides 2–6: One point per slide (headline + 1–2 sentences).
Slide 7: CTA slide.
```

---

## Reducing or expanding the notebook count

You don't need four notebooks. You can run with fewer:

**Minimum viable setup (1 notebook):**
Put everything — audience, platform, voice, topic — into one notebook. Update `queries.json` to query the same notebook ID for all keys.

**Two notebooks:**
- Notebook A: Audience + Topic research
- Notebook B: Platform + Voice reference

**Expanded setup (5+ notebooks):**
Add notebooks for: competitor analysis, customer testimonials, historical performance data, seasonal trends, etc.

---

## Changing the output format

Edit `config/content_engine.json`:

```json
"output": {
  "format": "markdown",
  "output_dir": "output/",
  "filename_prefix": "content"
}
```

Or edit `daily_content_engine.py` to route output directly to:
- A Google Sheet (via `gspread`)
- A Notion database (via `notion-client`)
- A Slack channel (via `slack-sdk`)
- An email draft (via `smtplib`)
