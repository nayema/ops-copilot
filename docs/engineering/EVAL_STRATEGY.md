# Evaluation Strategy

This document defines how correctness, quality, and regressions are evaluated in this repository. It is especially relevant for future AI/LLM/agent functionality, but applies to all code changes.

## Why Evaluation Exists

Evaluation prevents regressions, enforces expected behavior, and provides confidence that changes improve rather than degrade the system. Without systematic evaluation, quality degrades over time.

## Types of Evaluation

### Unit Tests

- Test individual functions and classes in isolation
- Fast execution (< 1 second for full suite)
- Must pass before any PR merge
- Cover both happy paths and error cases

### Contract Tests

- Validate API request/response schemas
- Ensure backward compatibility when contracts change
- Test validation rules (required fields, types, constraints)
- Prevent breaking changes to external interfaces

### Golden Tests

- Capture expected outputs for given inputs
- Detect unintended changes in behavior
- Update golden outputs only when behavior intentionally changes
- Serve as living documentation of system behavior

### Offline Evals (Future-Facing)

- Evaluate AI/LLM functionality against a fixed dataset
- Measure quality metrics (accuracy, latency, cost)
- Run before and after changes to detect regressions
- Must be reproducible and version-controlled

### Online Signals (Future-Facing)

- Monitor production behavior (error rates, latency, user feedback)
- Alert on anomalies or degradation
- Inform prioritization of fixes and improvements
- Complement but do not replace offline evals

## Principles

### Eval Before Optimization

Do not optimize code without first establishing evaluation metrics. You cannot know if an optimization improved things without measurement.

### Eval-Gated Changes

All changes that affect behavior must include or update relevant evaluations. A PR without tests is incomplete.

### Tests as Living Documentation

Tests document expected behavior. If behavior changes, tests must be updated. If tests are unclear, improve them.

### Prompting Without Evals is Not Acceptable

For AI/LLM functionality, prompt engineering without evaluation is unacceptable. Every prompt change must be evaluated against a test set to measure impact.

## Evaluation Requirements by Change Type

### API Changes
- Contract tests for new/updated endpoints
- Negative test cases (invalid inputs, missing fields)
- Backward compatibility tests if contracts change

### Bug Fixes
- Test that reproduces the bug (fails before fix, passes after)
- Regression test to prevent recurrence

### New Features
- Unit tests for core functionality
- Integration tests for end-to-end behavior
- Golden tests if output format is significant

### Refactoring
- All existing tests must pass
- No new tests required unless behavior changes

### Performance Changes
- Benchmark before and after
- Document performance characteristics
- Ensure no functional regressions

## Enforcement

- CI must run all evaluations and fail on any failure
- PRs without appropriate tests will be rejected
- Evaluations that are flaky or slow must be fixed or removed

## Future Work

As AI/LLM functionality is added:
- Establish offline eval datasets
- Define quality metrics (accuracy, latency, cost)
- Set up automated eval runs in CI
- Create dashboards for tracking metrics over time
