---
name: grill-behaviour
description: Grill a feature's behaviour (what it does, not how it's built) into a decision tree, the first phase before grill-design.
disable-model-invocation: true
---

Read [grill.md](grill.md) and run a grill by it, with the phase rules below on top. If a `domain-modeling` skill is available, load it too, for the glossary discipline.

## Phase

This is the `behaviour` phase of a two-phase tree: create the tree with `"phases": ["behaviour", "design"]`, tag every question you ask `behaviour`, and write `summary.behaviour` when the phase is done. If a tree for this feature already exists, resume its behaviour frontier.

## Scope: observable behaviour

Every question and answer describes the feature as its users and neighbouring systems observe it, in the project's domain language:

- actors, and what triggers the feature
- outcomes, rules and the states things move through
- edge cases, conflicts and limits
- failure as the user experiences it
- what is out of scope

The test for each question: would the answer hold whatever the tech stack? Read the code freely to learn how the system behaves today, and ask in terms of that behaviour.

When the user raises an implementation idea, park it as an `open` node in the `design` phase, phrased as a question ("Use X for Y?"), with `why` recording that it came up during behaviour. Then return to behaviour. `grill-design` will find it on its frontier.

## Done

The phase is done when no `behaviour` node is `open`, `summary.behaviour` is written, the validator passes, and the user confirms the behaviour is understood. Then tell the user the next step is `/grill-design`.
