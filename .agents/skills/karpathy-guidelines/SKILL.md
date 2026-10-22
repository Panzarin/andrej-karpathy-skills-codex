---
name: karpathy-guidelines
description: Write, review, debug, or refactor application code using the four Karpathy principles. Use for DEV work; operational troubleshooting and infrastructure configuration belong to karpathy-infra.
---

# Karpathy Guidelines

This is the DEV profile. Select it for software behavior, algorithms, APIs, application bugs, and code review. For infrastructure automation, select the profile by the system being changed: host, cluster, deployment, or runtime configuration work uses the INFRA profile. In mixed work, apply the relevant profile to each part without loading unrelated material.

Explicit user instructions and project-specific requirements take precedence over these general guidelines. Preserve existing authorization, sandbox, deployment, and change-management boundaries. Keep verification proportional to the task; do not interpret the examples below as a requirement to add tests for every trivial edit.

Behavioral guidelines to reduce common LLM coding mistakes, derived from [Andrej Karpathy's observations](https://x.com/karpathy/status/2015883857489522876) on LLM coding pitfalls.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them. Don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it. Don't delete it.

When your changes create orphans:
- Remove imports, variables, and functions that your changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" -> "Write tests for invalid inputs, then make them pass"
- "Fix the bug" -> "Write a test that reproduces it, then make it pass"
- "Refactor X" -> "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```text
1. [Step] -> verify: [check]
2. [Step] -> verify: [check]
3. [Step] -> verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

## Prepare a DEV project

When the user requests DEV project instructions, use [assets/project-instructions.md](assets/project-instructions.md) and replace `{{PROJECT_NAME}}` with the supplied name. It is self-contained for ChatGPT project instructions and can also be used as a local `AGENTS.md`. For an existing project, inspect its instructions and merge only missing guidance without discarding its rules. Preparing the profile does not authorize implementing the application or creating external resources.
