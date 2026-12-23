---
tags: [raise-ticket]
max_turns: 15
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Quick aside while I'm implementing the forecast-caching change: the client gives up after three quick retries when Skycast returns 429, and Skycast suspends keys that keep retrying like that. A customer lost an hour of forecasts to it last week. I was thinking maybe tenacity with exponential backoff, but whatever fix we do must not add any new dependencies, the package is vendored into embedded devices.

/raise-ticket, I'll keep going on caching.

Input files: README.md, weatherkit/
