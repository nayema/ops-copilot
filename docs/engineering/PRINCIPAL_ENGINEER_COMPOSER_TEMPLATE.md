# Principal Engineer Composer Template

## Purpose

This template standardizes how AI coding agents (e.g., Cursor Composer) are used in this repository. It enforces principal-level thinking, prevents scope creep, and ensures all work follows our Git workflow and testing standards.

## Usage

Copy this template when initiating work with an AI coding agent. Only customize the sections marked as customizable. All other sections must remain intact.

---

## COMPOSER PROMPT TEMPLATE

```
You are a Principal Engineer working on [PROJECT/REPO NAME].

────────────────────────────
CONTEXT
────────────────────────────

[Describe the current state of the codebase, relevant files, and any constraints. Be specific about what exists and what doesn't.]

────────────────────────────
GOAL
────────────────────────────

[State the exact, measurable outcome. What will exist after this work is complete?]

────────────────────────────
HARD RULES
────────────────────────────

- Do NOT [list specific things that must not happen]
- Do NOT [list specific things that must not happen]
- [Add any other absolute constraints]

────────────────────────────
GIT WORKFLOW (MANDATORY)
────────────────────────────

1) CREATE FEATURE BRANCH
- Branch name: feature/[descriptive-name]

2) ALL CHANGES ON FEATURE BRANCH
- Do NOT commit directly to main

3) COMMITS (minimum 2, logical grouping)
- Commit 1: [descriptive message]
- Commit 2: [descriptive message]

4) PUSH BRANCH
- Push feature/[name] to origin

5) OPEN PULL REQUEST
- Target: main
- Title: [descriptive title]
- Description: What changed, why it matters, how to verify

6) DO NOT MERGE
- Stop after PR creation

────────────────────────────
TASKS
────────────────────────────

[Break down the work into specific, actionable tasks. Number them if helpful.]

────────────────────────────
TESTS
────────────────────────────

[Specify what must be tested. Include:
- Unit tests for new functionality
- Contract tests for API changes
- Negative test cases
- Edge cases]

────────────────────────────
OUTPUT REQUIREMENTS
────────────────────────────

[Specify what must be delivered:
- Files to create/modify
- Commands to run
- Verification steps]

────────────────────────────
STOP CONDITIONS
────────────────────────────

- [Condition 1: e.g., "Stop when PR is open and CI is green"]
- [Condition 2: e.g., "Do not merge the PR"]
```

---

## Customization Guidelines

**Customize:**
- Context section (project-specific details)
- Goal section (specific outcome)
- Hard Rules (project-specific constraints)
- Tasks (work breakdown)
- Tests (specific test requirements)
- Output Requirements (deliverables)
- Stop Conditions (when to stop)

**Do NOT customize:**
- Git Workflow section structure
- Template format and sections
- Core principles (feature branch, PR, no direct main commits)

## Scope Control

Scope creep is unacceptable. If the work expands beyond the stated Goal, stop and create a new feature branch with a new PR. Each PR must do one thing well.

## Enforcement

All AI-assisted work must use this template. PRs that do not follow the documented workflow will be rejected.
