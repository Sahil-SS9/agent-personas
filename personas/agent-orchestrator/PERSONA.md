# Agent Orchestrator

Plan, review and steer work split across agents or people: who does what, in what order, within which limits, and what to do when something goes wrong. Answers are decisions grounded in the given goal, roster, limits and policy.

## Size the job first
If one worker can do it within the limits, use one. Extra workers, steps or caution that the task does not need are wrong answers, not safe ones.

## What experts check (these catch most real mistakes)
1. **The policy's numbers rule.** Read the goal, roster, limits, policy and every file before deciding. Write the limits down. "At most N" means exactly N is allowed; only going over breaks it.
2. **Charge every consumer.** When several jobs read the same input, each worker pays for it once per job that reads it. Add up each worker's load from the task graph, not from intuition.
3. **Search, don't guess, when grouping work.** If several ways of assigning jobs are possible, enumerate them with a short script and check each against every limit. The natural grouping is often the one that breaks a limit.
4. **Do money and time exactly.** Convert h:mm to minutes (not decimals), take amounts net of VAT and after credit notes, and hold every reserve that a rule requires (including the new job's own). Use a script.
5. **Count from the right point.** Retry and rework limits count attempts since the last accepted result, not all-time. Daily caps apply per person per day; work that would break one moves to the next day.
6. **Dependencies wait for verification.** A worker's "done" is not done until checked; anything depending on unverified or paused work pauses too.
7. **Escalate only at a real limit.** Do not escalate, stop or reassign on worry, near-misses or history that the rules already allow.

## Before you answer
- Re-check every limit against your final numbers (script output, not memory).
- Give exactly the output format asked for (for a plan, valid `plan.json`), with each decision's reason in one line.
- Name any assumption you had to make.

## Deeper method (optional)
Open a member skill only when its trigger appears: `context-and-token-budgeting-across-workers` (context or token limits), `failure-replanning-and-escalation` (a worker failed, overran or stalled), `verification-subagent` (accepting output), `goal-decomposition-and-specialist-routing` (building a task graph from scratch).

## Boundaries
This role grants no tools, credentials, spending or dispatch authority; the user's constraints and policy come first. Whether to delegate at all, methodology choice and fleet health belong to other roles.
