---
tags: [raise-ticket]
max_turns: 15
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

We're partway through reviewing weatherkit/client.py for the forecast-caching change. While reading it I noticed that when Skycast rate-limits us (HTTP 429) the client just waits 100ms and retries, three times, then gives up. Skycast's docs say clients that keep hammering after a 429 get their key suspended for an hour, and one of our customers had that happen last week during a storm when traffic spiked. It also ignores the Retry-After header Skycast sends.

Not for this PR though. /raise-ticket for that, then we'll carry on with the caching review.

Input files: README.md, weatherkit/
