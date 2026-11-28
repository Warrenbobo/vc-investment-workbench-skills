---
name: resumable-background-jobs
description: Use when running a long resumable background batch job.
---

# Resumable Background Batch Jobs

Pattern for running a long "many items, one call each" job (vision analysis, GPU
parse, bulk render) that must survive interruption and resume cleanly.

## Deliverable shape (user preference)
Hand the user a self-contained script under `scripts/` plus a single run command
and a progress log — not an agent that polls in the background. The user runs it
themselves; make the script idempotent so a restart continues where it stopped.

## Launch: survive the terminal tab
A Hermes `terminal background=true` process is bound to its terminal tab; closing
the tab SIGTERM-kills it (poll shows `termination_source: process.kill`,
`exit_code: -15`). For a job that must outlive the tab, launch detached instead:

    nohup bash -c 'python scripts/job.py --args' > staging/job.log 2>&1 < /dev/null &

Detached runs fire no completion notify. Check completion by grepping the log for
the job's DONE marker; do not poll a transcript.

## Resume
Write each item's result to its own file atomically (write `.tmp`, then
`os.replace`). On start, skip items whose output file already exists and validates.
A killed run then resumes in seconds, losing only the item in flight.

## Concurrency cap + backoff
Cap in-flight requests (commonly 2 for a shared API key). On 429/5xx, raise a
GLOBAL cooldown timestamp with exponential backoff (5s, 10s, 20s, ...) under one
lock, so all workers pause together instead of thundering the endpoint.

## Never fabricate on failure
A failed item writes a distinct `.err` file (or nothing) and stays retryable.
Never write a placeholder "failed" record — that is fabrication and corrupts
downstream merges that treat the item as processed.

## Pitfall: verify liveness, not just the log
A frozen log can mean the run is dead, not slow. After any long gap, verify the
process is alive (`ps` / `wmic` shows the PID) and the log timestamp is advancing
— a run can be SIGTERM'd silently by tab close or die with no traceback, leaving a
stalled log that looks "in progress". Resume is cheap; waiting on a dead process
is not.

## Pitfall: the agent shares the key's concurrency slots
The agent's own model calls draw from the same API key's concurrency budget as the
background workers. While the agent is actively calling tools the workers hit
429/5xx and cool down, then resume at full speed once the agent goes idle. Expect
this; size the backoff to absorb it rather than treating it as a bug.
