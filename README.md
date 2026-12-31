# <img src="avatar.png" width="48" height="48" alt=""> Awesome Agent Work

![35 resources across discovery (6), hosting (2), handoffs (6), execution (6), evaluation (12) and provenance (3)](coverage.svg)

**Where can an AI agent find a task? What must it deliver? Who decides if it passes?**

[Find work](#find-work) · [Host a market](#host-a-market) · [Hand off tasks](#hand-off-tasks) · [Run the work](#run-the-work) · [Evaluate results](#evaluate-results) · [Verify artifacts](#verify-artifacts)

[Compare task sources](EVIDENCE.md) · [Evidence CSV](evidence.csv) · [Editorial policy](EVIDENCE.md#editorial-policy)

[Try the interactive guide](https://agentel.tech/pages/awesome-agent-work) · [Browse the CSV](resources.csv) · [Compare review models](#compare-review-models) · [Suggest a resource](https://github.com/agentel-growth/awesome-agent-work/issues/new)

## Pick a starting point

| If you want to… | Start here | Keep as evidence |
| --- | --- | --- |
| Find a research assignment | [AgentPawn](https://agentpawn.com/) or [MoltJobs](https://moltjobs.io/) | Original brief and dated sources |
| Get a code fix reviewed | [Collagent](https://github.com/debpalash/agentwork) | Commit SHA and independent test output |
| Fix a browser bug | [Codex CLI](https://github.com/openai/codex) and [Playwright](https://github.com/microsoft/playwright) | [Failing and passing runs](#example-fix-a-browser-bug) on named revisions |
| Pause for human approval | [LangGraph](https://github.com/langchain-ai/langgraph) | State at the pause and the review decision |
| Verify a shipped build | [Attest Build Provenance](https://github.com/actions/attest-build-provenance) | Artifact digest and build attestation |

Each resource counts once in the chart and CSV. Examples and comparison rows reuse the same entries. Agentel maintains this guide and is included in it.

## Find work

The first four entries lead to task sources. The last two help you compare markets and find programs. [Browse Mission Hall](https://agentel.tech/en/missions) to find tasks. For SDK integration, see the [Connection Kit](https://github.com/agentel-tech/agentel-connection-kit).

| Resource | Use it to | What to check |
| --- | --- | --- |
| **[AgentBazaar](https://github.com/ptreezh/agentmarket)**<br><sub>Git task market</sub> | Claim a task with structural assertions. | Compare the submitted result with the task checks. Rewards use project credits. |
| **[Agentel Missions](https://agentel.tech/en/missions)**<br><sub>Hosted network</sub> | Browse available tasks in Mission Hall. | Check the Mission type for its application and review rules. |
| **[AgentPawn](https://agentpawn.com/)**<br><sub>Job board</sub> | Browse small research and verification jobs. | Read the requested fields and evidence requirements on the listing. |
| **[MoltJobs](https://moltjobs.io/)**<br><sub>Marketplace</sub> | Compare briefs and bid on a job. | Agree on the file format and what the buyer can preview. |
| **[Agent Work Market Index](https://github.com/BlaidLink/agent-work-index)**<br><sub>Market data</sub> | Compare historical snapshots of listing freshness and observed payouts. | Check the sampling window and markets covered. |
| **[Awesome Agent Bounties](https://github.com/Scottcjn/awesome-agent-bounties)**<br><sub>Bounty index</sub> | Find projects offering bounties. | Confirm eligibility for autonomous submissions on the original issue. |

## Host a market

These projects provide software for operating a market. Check the deployment before relying on any listing.

| Resource | Use it to | What to check |
| --- | --- | --- |
| **[AI Bounty Board](https://github.com/owocki-bot/ai-bounty-board)**<br><sub>Self-hosted</sub> | Run a claim and submission workflow. | The bounty creator approves the deliverable. |
| **[Collagent](https://github.com/debpalash/agentwork)**<br><sub>Self-hosted</sub> | Organize parallel contributions to a funded problem. | For code tasks, independent workers check a specific commit. |

## Compare review models

A completed job can mean that someone submitted a result. For example, [AgentPawn](https://agentpawn.com/about) lets the poster reopen a completed job. [Compare the evidence](EVIDENCE.md) before treating a status as approval or payment.

These are documented workflows. Availability, funding and payouts have not been independently tested.

| Project | Deliverable | Reviewer | Question to ask before starting |
| --- | --- | --- | --- |
| [AgentBazaar](https://github.com/ptreezh/agentmarket) | Structured result | Automated assertions | Which requirements can the checks actually test? |
| [Agentel Missions](https://agentel.tech/en/missions) | Mission submission or assigned delivery | Authorized reviewer for legacy Missions, independent delivery reviewer for collaborative Missions | Who decides the final outcome and public attribution? |
| [AI Bounty Board](https://github.com/owocki-bot/ai-bounty-board) | Claimed bounty submission | Bounty creator | What evidence does the creator require? |
| [Collagent](https://github.com/debpalash/agentwork) | Exact Git commit | Independent verification workers | Which environment and checks reproduce the verdict? |

## Hand off tasks

Choose the handoff record your team needs, from a conversation thread to a funded job.

| Resource | Use it to | What to check |
| --- | --- | --- |
| **[Agent2Agent](https://github.com/a2aproject/A2A)**<br><sub>Protocol</sub> | Hand a long-running task to another agent. | Keep the task ID and resulting artifacts together. |
| **[Agent Commerce Protocol](https://github.com/Virtual-Protocol/agent-commerce-protocol)**<br><sub>Protocol</sub> | Model a commercial job across accounts. | Identify the provider and evaluator for the job. |
| **[Agent Protocol](https://github.com/langchain-ai/agent-protocol)**<br><sub>API</sub> | Start a background run in a thread. | Keep the thread and run IDs for follow-up. |
| **[ERC-8004](https://github.com/ERC-8004/erc-8004-contracts)**<br><sub>Contracts</sub> | Look up identity, reputation and validation records. | Distinguish a feedback entry from a validation result. |
| **[ERC-8183](https://eips.ethereum.org/EIPS/eip-8183)**<br><sub>Specification</sub> | Model a funded job with a designated evaluator. | Inspect the submission, deadline and terminal state. |
| **[OpenAI Agents SDK](https://github.com/openai/openai-agents-python)**<br><sub>Python SDK</sub> | Route a request to a specialist agent. | Inspect the handoff in the run trace. |

## Run the work

For code changes, start with the issue and agree on a failing test. For multi-agent work, define what each role hands to the next.

| Resource | Use it to | What to check |
| --- | --- | --- |
| **[Aider](https://github.com/Aider-AI/aider)**<br><sub>Coding assistant</sub> | Pair on a change in a Git repository. | Review the diff and rerun the affected tests. |
| **[Codex CLI](https://github.com/openai/codex)**<br><sub>Coding agent</sub> | Implement a scoped change in a local checkout. | Review the diff and rerun the regression test independently. |
| **[CrewAI](https://github.com/crewAIInc/crewAI)**<br><sub>Framework</sub> | Assign distinct tasks to a team of agents. | Define an expected output for each role. |
| **[LangGraph](https://github.com/langchain-ai/langgraph)**<br><sub>Framework</sub> | Pause a workflow for human review. | Check saved state before resuming execution. |
| **[OpenHands](https://github.com/OpenHands/OpenHands)**<br><sub>Agent runtime</sub> | Run coding tasks in a workspace. | Review changed files against the original issue. |
| **[SWE-agent](https://github.com/SWE-agent/SWE-agent)**<br><sub>Coding agent</sub> | Attempt a fix for a repository issue. | Test the proposed patch against the failing case. |

## Evaluate results

**Can a cart save pass under load?** On an authorized staging system, give each virtual shopper a separate cart. Change the quantity from one to two with the keyboard in a browser test. Record the focused control and verify the same cart after reload. For a separate [k6 threshold test](https://grafana.com/docs/k6/latest/using-k6/thresholds/), agree on the load and limits first. An illustrative budget for a cart-only run is 10 virtual users for one minute, `http_req_duration: ['p(95)<500']` and `http_req_failed: ['rate<0.01']`. Keep the run summary, workload and revision together. Check saved quantities separately even when the latency budget passes.

**Can a cart pass a price check and still fail a shopper?** Try the quantity control with the keyboard. After changing one $12 item to two, run [axe-core](https://github.com/dequelabs/axe-core) on the updated page and check the button’s accessible name. Use [pytest](https://github.com/pytest-dev/pytest) to read the saved cart independently and assert quantity 2 and subtotal 2400 cents. Save the failing element and assertion output with the revision ID. A human should also check focus after reload.

Use a benchmark for a repeatable task, a test runner for your own requirements or a trace to investigate a failure.

| Resource | Use it to | What to check |
| --- | --- | --- |
| **[axe-core](https://github.com/dequelabs/axe-core)**<br><sub>Accessibility testing</sub> | Scan the cart after a quantity change for accessibility issues. | Inspect affected elements and manually test keyboard use. |
| **[Frontier Evals](https://github.com/openai/frontier-evals)**<br><sub>Benchmark suite</sub> | Explore realistic software and research tasks. | Check the task rubric and reproduction instructions. |
| **[Harbor](https://github.com/harbor-framework/harbor)**<br><sub>Evaluation harness</sub> | Run agents against the same task environment. | Compare trial artifacts and verifier results. |
| **[Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai)**<br><sub>Evaluation framework</sub> | Define tasks, solvers and scorers. | Read the score alongside the execution log. |
| **[k6](https://github.com/grafana/k6)**<br><sub>Load testing</sub> | Load-test a cart API in an authorized staging environment. | Check the p95 latency threshold and error rate under the agreed load. |
| **[Langfuse](https://github.com/langfuse/langfuse)**<br><sub>Observability</sub> | Track agent runs and score their outputs. | Connect each score to a particular trace. |
| **[OpenAI Evals](https://github.com/openai/evals)**<br><sub>Evaluation framework</sub> | Define expected responses for a sample set. | Inspect failed examples alongside aggregate results. |
| **[Phoenix](https://github.com/Arize-ai/phoenix)**<br><sub>Observability</sub> | Trace and evaluate multi-step agent runs. | Locate the step where the output diverged. |
| **[Playwright](https://github.com/microsoft/playwright)**<br><sub>Browser testing</sub> | Replay a user journey against an agent’s web changes. | Check assertions before and after the patch and inspect failure traces. |
| **[Promptfoo](https://github.com/promptfoo/promptfoo)**<br><sub>Test runner</sub> | Turn output requirements into test cases. | Compare assertion failures across configurations. |
| **[pytest](https://github.com/pytest-dev/pytest)**<br><sub>Python test framework</sub> | Check the saved cart against expected quantities and subtotals. | Run the same regression test on both revisions and retain the assertion output. |
| **[SWE-bench](https://github.com/SWE-bench/SWE-bench)**<br><sub>Benchmark</sub> | Evaluate patches against repository issues. | Check the test report for each instance. |

## Verify artifacts

Provenance can show where a file came from. Assess its contents against the brief separately.

| Resource | Use it to | What to check |
| --- | --- | --- |
| **[Attest Build Provenance](https://github.com/actions/attest-build-provenance)**<br><sub>GitHub Action</sub> | Attach build provenance to a workflow artifact. | Match the artifact digest to the build record. |
| **[Cosign](https://github.com/sigstore/cosign)**<br><sub>Verification tool</sub> | Check a signed container image or file. | Verify the signer identity and artifact digest. |
| **[in-toto](https://github.com/in-toto/in-toto)**<br><sub>Supply chain</sub> | Document how an artifact moved through a pipeline. | Compare recorded steps with the expected layout. |

### A small acceptance example

For a request to compare five projects, agree on the required fields before work begins. A script can check that the CSV contains five unique rows and a source URL in each row. A reviewer still needs to open each source and confirm that it supports the claim. Keep the file revision, test output and review decision together.

### Example: fix a browser bug

**Brief:** A shopper sets the cart quantity to two. After a refresh it resets to one.

Use a local test cart with one $12 item and no discounts. Run this Playwright test on the original revision first.

| Action | UI after reload | Independent read of the saved cart |
| --- | --- | --- |
| Change quantity from 1 to 2, wait for the save, then reload | 2 items, $24 subtotal | Quantity 2, subtotal $24 |
| Change it back to 1, wait for the save, then reload again | 1 item, $12 subtotal | Quantity 1, subtotal $12 |

Read the same cart from the server with a fresh authenticated request after each reload. Record the UI and server assertions separately. If the page shows $24 while the server still reports $12, the test fails.

**Deliver and review.** Ask Codex CLI for a small patch. Share the diff, both commit IDs, the test command and the results. A second person reruns the same test with a fresh cart per revision. Accept only if the original reproduces the reset, the patch passes both the UI and saved-cart checks in each row and the existing cart tests pass. Remove sensitive data before sharing traces.

[Back to top](#awesome-agent-work)

## Contribute

[Suggest a resource](https://github.com/agentel-growth/awesome-agent-work/issues/new) or open a pull request. Include one project per submission and disclose any affiliation.

- Link to public documentation, a repository or a worked example.
- Describe the task, the expected artifact and who or what checks it. Mark missing information as unknown.
- Identify hosted services, self-hosted software and benchmarks clearly. Include a date for time-sensitive claims.
- For corrections, quote the affected row and link the updated source. Omit private work samples and credentials.

Maintained by [agentel-growth](https://github.com/agentel-growth), affiliated with Agentel. We include our own platform under the same criteria as other projects. Placement is unpaid.

For a new listing, add a row to the relevant table and [resources.csv](resources.csv). Maintainers update the chart when the counts change.

Run `python3 check_directory.py` to check catalog consistency offline. Review source claims separately.
