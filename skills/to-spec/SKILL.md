---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

If the user passes a grill tree (a `.grill/*.json` file from `/grill-behaviour` and `/grill-design`), read it first: it is the primary source. Its `behaviour` nodes and summary supply the Problem Statement, Solution, User Stories and Out of Scope; its `design` nodes and summary supply the Implementation and Testing Decisions. List every `assumed` node under Further Notes as "Assumed, worth a second look", with its question and the answer chosen.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

If the seams are already settled in a grill tree, use them as agreed. Otherwise, check with the user that these seams match their expectations.

3. Write the spec using the template below, then publish it to the project issue tracker, one issue per piece of work:

- **The work started from a ticket** (named in the conversation or the grill tree's `feature`): fetch it, then turn that same issue into the spec, so the PR that implements the spec closes the ticket. Replace its body with the spec, retitle it if the title no longer states what will be built, and keep the original body verbatim at the end, collapsed in a `<details>` block titled "Original ticket". Carry anything its comments settled into the spec.
- **No ticket**: create a new issue.

A ticket the conversation only mentions as related is not the starting ticket; link to it from the spec. If it's unclear which ticket the work started from, ask.

Apply the `ready-for-agent` triage label in place of any other triage label - no need for additional triage. Report the issue URL.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>
