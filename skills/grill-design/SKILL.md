---
name: grill-design
description: Grill how a settled behaviour fits the codebase's design (modules, seams, contracts, architecture), the phase after grill-behaviour.
disable-model-invocation: true
---

Read [grill.md](grill.md) and run a grill by it, with the phase rules below on top. If `codebase-design` and `domain-modeling` skills are available, load them too: use the `codebase-design` vocabulary in every question, and `domain-modeling` for ADRs.

## Gate

Load the tree from `.grill/`; if there are several, ask which feature. Start only when `summary.behaviour` exists and no `behaviour` node is `open`. Otherwise, offer to resume `/grill-behaviour` and stop.

## Phase

This is the `design` phase: tag new questions `design`. Each design node must trace back to the behaviour it serves: list in `depends_on` the behaviour nodes it serves directly, or the design nodes it builds on, which themselves trace back. Open `design` nodes already in the tree (implementation ideas parked during behaviour) start on your frontier.

Before the first round, dispatch a sub-agent to map the parts of the codebase the behaviour touches, so your questions and recommendations rest on the code as it stands.

## Scope: the shape of the solution

Open with **fit**: does the behaviour fit the current architecture, or does it need a system-level change (a new service, datastore, integration pattern)? The answer sets the altitude for the rest:

- **Fits**: work at module level: which modules change or appear, their interfaces, where the seams go, how deep each module is.
- **System-level change**: settle the architectural choice first and record it as an ADR, then descend to module level.

Either way, also settle:

- **Contract shapes**: schema changes and API contracts by meaning and shape ("an Order gains a cancellation reason, required once cancelled"). Concrete syntax (column types, endpoint paths) is left to implementation.
- **Test seams**: where the feature will be tested. Prefer existing seams, the highest seam possible, and as few as possible.

When a design question exposes a behaviour gap, add it as an `open` `behaviour` node, ask it in the next round, then carry on with design.

## Done

The phase is done when no node in either phase is `open`, `summary.design` is written, the validator passes, and the user confirms the design is understood. Then tell the user the next step is `/to-spec .grill/<feature-slug>.json`.
