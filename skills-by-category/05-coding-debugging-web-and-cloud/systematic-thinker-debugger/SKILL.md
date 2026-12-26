---
name: systematic-thinker-debugger
description: Enforces structured hypothesis-driven reasoning and root-cause debugging using working notes so the agent never guesses blind patches or loops on broken fixes. Use when debugging errors, diagnosing flaky tests, investigating performance bottlenecks, or solving hard multi-variable logic problems. Do not use for simple greenfield boilerplate generation.
---

# Systematic Thinker & Root-Cause Debugger

Replaces "shotgun debugging" with disciplined reproduction, evidence logging, root-cause isolation, and regression testing.

## When to Use

- Fixing stack traces, failing builds, runtime crashes, race conditions, or silent data bugs
- Diagnosing UI/network failures (with Chrome DevTools or Playwright MCP)
- Solving complex logic or architectural puzzles where prior attempts failed

## Steps

1. **Reproduce & Capture Exact Evidence First:**
   Read the complete stack trace, failing test output, or browser console/network error. Do not propose a code patch before locating the exact failing line and input state.
2. **Log Working Hypotheses (`working_notes` / Sequential Thinking):**
   Formulate 2-3 ranked hypotheses for *why* the failure occurs:
   - Record **Confirmed Evidence** (what logs/code prove)
   - Record **Key Assumption** to test next
   - Design the smallest single check (a log line, minimal repro command, or symbol trace) that falsifies Hypothesis #1.
3. **Isolate Root Cause vs Symptom:**
   Trace data backward from the crash site to where invalid state first entered. Fix the origin (or boundary validation), not just a null-check band-aid downstream unless appropriate.
4. **Write or Run a Regression Proof:**
   Verify that the reproduction command fails before (or matches the bug) and passes cleanly after your minimal fix, then run neighboring tests to ensure zero collateral breakage.
5. **Summarize in 3 Lines:**
   Report: (1) Root Cause, (2) Exact Fix Applied, and (3) Verification Command & Result.

## Gotchas

- Never stack a second speculative patch on top of a failed speculative patch. Revert the failed diff (`git checkout -- <file>`) before testing Hypothesis #2.
- If 2 distinct hypotheses fail consecutively, pause and surface the diagnostic findings cleanly before modifying more files.
