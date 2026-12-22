---
name: grill-core
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it. The tree lives on disk as JSON (see [The tree file](#the-tree-file)), so a grill survives summarisation and resumes in a later session.

## Rounds

The **frontier** is every open decision whose `depends_on` are all settled or assumed: the questions you can ask _now_ without guessing at answers you haven't heard yet. Each round, ask **2–3** frontier questions, picking those that unblock the most of the tree first. Number questions across the whole session (Q1, Q2, … never restarting) and give your recommended answer for each. Then wait for the user's answers.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round of answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Add the newly visible decisions to the tree as `open` nodes, write the file, then ask the next round. A question whose answer depends on another question still open belongs to a _later_ round.

Finding _facts_ is your job, never the user's. When a question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

## The tree file

Path: `.grill/<feature-slug>.json` at the repo root, the slug taken from the user's one-line ask. If a tree for this feature already exists, load it and resume from its frontier. When creating `.grill/`, add `.grill/` to the repo's `.gitignore` if it isn't already listed.

```json
{
  "feature": "One-line ask, in the user's words",
  "phases": ["general"],
  "summary": { "general": "Short prose summary of what was decided in this phase" },
  "nodes": [
    {
      "id": "q1",
      "phase": "general",
      "question": "Should re-opened Orders keep their original number?",
      "status": "settled",
      "answer": "Yes, keep the original number",
      "why": "Customers quote the number on support calls",
      "depends_on": []
    }
  ]
}
```

- `phases`: ordered. A plain grill uses `["general"]`; a phase skill supplies its own list. A node may depend only on nodes in its own or an earlier phase.
- `status`:
  - `open`: not yet answered. `answer` is `null`.
  - `settled`: the user decided, including by accepting your recommendation.
  - `assumed`: the user handed the call to you ("your call", "don't care") or deferred it; `answer` records your choice. Assumed nodes get flagged downstream for a second look.
- `why`: one line of reasoning, or where the question came from. `null` if none was given.
- `summary`: one entry per phase, written when that phase's frontier empties.

Write the file after every round of answers, then run:

```sh
python3 <this skill's directory>/validate.py .grill/<feature-slug>.json
```

Fix the file until it prints `ok`.

## Done

The grill is done when the frontier of the current phase is empty: every node of that phase is `settled` or `assumed`, every fact looked up, nothing left silently assumed, and that phase's `summary` written. Do not act on the tree until the user confirms you have reached a shared understanding.
