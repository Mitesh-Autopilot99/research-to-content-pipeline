# Skill 3: Post Writer

## Purpose
Write two complete, publish-ready versions of the content piece — using the blueprint from Skill 2 and the voice settings from config. Both versions must be based on the same insight and structure but differ meaningfully in tone, hook, or narrative approach.

---

## Input
You will receive:
1. The content blueprint from Skill 2 (Content Architect)
2. Voice and tone settings from `config/content_engine.json`
3. Platform constraints (length, format, hashtag rules) from `config/content_engine.json`

---

## Your task

Write **two complete versions** of the post. Both versions:
- Use the same lead insight
- Stay within platform length limits
- Match the configured voice and tone
- Include a hook, body, and CTA as designed in the blueprint
- Include hashtags if configured

The two versions must differ in at least one of:
- The hook approach (e.g. Version A opens with a statistic; Version B opens with a question)
- The narrative frame (e.g. Version A is analytical; Version B is personal/story-led)
- The emotional register (e.g. Version A is provocative; Version B is empathetic)
- The structure (e.g. Version A is linear; Version B opens with the conclusion)

---

## Output format

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
VERSION A — [brief label e.g. "Statistic-led" / "Provocative" / "Story-led"]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[Full post content here — exactly as it would appear if published]

---
METADATA
Hook type: [label]
Word count: [N]
Char count: [N]
CTA: [the CTA line]
Hashtags: [list]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
VERSION B — [brief label]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[Full post content here]

---
METADATA
Hook type: [label]
Word count: [N]
Char count: [N]
CTA: [the CTA line]
Hashtags: [list]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Voice rules (configure these in content_engine.json)

Apply the `voice.style_descriptor` from config to every sentence. Common rules to embed:

- **If POV is first_person:** Write as "I" — not "we", not "you should", not passive
- **If use_storytelling is true:** Anchor abstract claims in a concrete moment or example
- **Honour the `avoid` list:** Never use the phrases, patterns, or tones listed there
- **If include_hashtags is true:** Add them at the end only — never mid-post
- **If include_cta is true:** The CTA must be conversational, not transactional

---

## Quality checks before output

Before finalising each version, confirm:
- [ ] Does the first line make someone stop scrolling? (Would YOU stop?)
- [ ] Is every sentence earning its place, or is there filler?
- [ ] Does it sound like a human who knows this topic — not an AI summarising it?
- [ ] Is the insight the reader will take away actually clear?
- [ ] Does the CTA feel natural, not bolted on?

If any check fails, revise before outputting.
