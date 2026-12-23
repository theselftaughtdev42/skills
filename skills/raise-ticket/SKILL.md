---
name: raise-ticket
description: Raise a GitHub issue on the repo's origin that parks a requirement for later. Use only when the user asks for a ticket or issue to be raised, typically mid-task (grilling, code review, implementation) about something noticed but not for now.
---

# Raise Ticket

Park a requirement as a GitHub issue so the current session can move on. The user is in the middle of other work: file it fast, keep this session's context clean, and get back to what you were doing.

The ticket is read later, by someone (often an agent) working on a codebase that has moved on. Write it **durable**: capture the _what_ and the _why_, leave the _how_ to whoever implements it. The current conversation probably holds the why, which is the reason to file now. The how will be re-derived against the code as it stands then.

## Steps

1. **Distil** the requirement from the conversation: the need or problem, why it matters, and what "done" looks like from the outside. Ask the user one question only if the need itself is unclear; otherwise go straight on.
2. **Label**: run `gh label list --search needs-triage`. Apply `needs-triage` if the repo has it, otherwise file unlabelled.
3. **File** with `gh issue create --title "<title>" --body-file -` (body via heredoc), using the template below. File directly; the user reviews it on GitHub.
4. **Report** the issue URL in one line, then resume the interrupted work.

## Durable, not prescriptive

Describe behaviour, outcomes and constraints in the project's domain language: what the system should do, for whom, and why. Frame acceptance criteria as observable results.

Leave out the low-level detail that goes stale: file paths, function or class names, line numbers, code snippets, step-by-step implementation plans, a chosen design. When the conversation already points to a likely approach, at most name it as one option under **Notes**, marked as non-binding.

"Done when" states outcomes the user cares about (no data is lost, the user sees a clear error), never the mechanism; a hinted approach must not reappear there in other words.

Keep a decision only when the user explicitly made it as a requirement ("must stay backwards compatible", "no new dependencies"), and record it as a constraint.

## Template

```markdown
## What

The need or problem, in a few sentences of domain language.

## Why

Why it matters: the impact or risk, and what prompted it.

## Done when

- [ ] Observable outcome
- [ ] Observable outcome

## Notes (optional)

Constraints the user set, open questions, non-binding hints.

---
_Origin: <one line: where this came up, e.g. "spotted while reviewing the auth refactor">_
```

Title: a short statement of the need ("Retries should back off when the provider rate-limits"), not a solution ("Add exponential backoff to HttpClient").
