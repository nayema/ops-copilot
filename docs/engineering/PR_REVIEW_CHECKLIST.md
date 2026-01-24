# PR Review Checklist

Use this checklist for every pull request before approval. All items must be verified.

## Scope & Intent

- [ ] Does the PR do only what it claims in the title and description?
- [ ] Are there unrelated changes or "while I was at it" modifications?
- [ ] Is the scope appropriate for a single PR (not too large, not too fragmented)?

## Architecture & Design

- [ ] Are API contracts clearly defined and documented?
- [ ] Are new abstractions justified? (Do they solve a real problem?)
- [ ] Is the design consistent with existing patterns in the codebase?
- [ ] Are dependencies appropriate? (No unnecessary additions)
- [ ] Are error cases handled explicitly?

## Tests

- [ ] Do tests cover the new behavior?
- [ ] Are negative test cases included? (Invalid inputs, error paths)
- [ ] Do tests run successfully locally?
- [ ] Are edge cases considered?
- [ ] Do tests serve as documentation? (Can you understand behavior from tests?)

## Git Hygiene

- [ ] Are commits logically grouped? (Not one giant commit, not excessive micro-commits)
- [ ] Do commit messages clearly describe what changed and why?
- [ ] Is the PR description complete? (What changed, why it matters, how to verify)
- [ ] Is the branch name descriptive? (feature/..., fix/..., etc.)

## Operational Concerns

- [ ] Is logging appropriate? (Structured, includes trace_id where relevant)
- [ ] Are errors handled gracefully? (No uncaught exceptions in happy path)
- [ ] Are failure modes considered? (What happens when dependencies fail?)
- [ ] Is the code readable without excessive comments? (Self-documenting where possible)

## Documentation

- [ ] Is README updated if user-facing behavior changed?
- [ ] Are docstrings present for public APIs?
- [ ] Are architecture decisions documented if significant?

## CI/CD

- [ ] Does CI pass? (All tests green)
- [ ] Are any CI failures addressed?

## Approval Criteria

A PR is ready to merge when:
- All checklist items are verified
- At least one reviewer has approved
- CI is green
- No blocking comments remain

## Rejection Criteria

A PR must be rejected or sent back for changes if:
- Scope creep is present
- Tests are missing or inadequate
- Architecture violates established patterns without justification
- Git hygiene is poor (messy commits, unclear messages)
- Operational concerns are not addressed
