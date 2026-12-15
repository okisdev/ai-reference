---
name: compare-products
description: Compare our product with competitors or adjacent products on user tasks, parity, benchmarks, and where we could stand out.
argument-hint: "[products] [user task or decision]"
---

## Instructions

**The one rule: compare the same user outcome and limit each verdict to what the evidence supports.** Give the reader a decision they can trace to a task, reproduce under stated conditions, and revise when a specific test changes the evidence. Open [examples/comparison.md](examples/comparison.md) before reporting and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. Identify the decision, audience and alternatives from `$ARGUMENTS` or the conversation. Include our current experience as the baseline when relevant. Explain why each adjacent product serves the same need. For a survey or adaptation of a particular design, interaction or API pattern, suggest `mirror-reference` when installed.
2. Size the work by products, tasks and trials. For work over a few minutes, give the scope and time estimate before research, run `date` at each step and report any step exceeding twice its estimate. Mark skipped steps with `skip: <reason>`.
3. Define each task before inspecting features. Specify the user's starting state, constraints, successful result, failure and recovery path, and what difference would change the decision. Weight frequent or costly outcomes ahead of feature counts.
4. Check current primary evidence for each product, including ours. Cite the relevant manual, plan limits and release notes by link, version and date or supplied evidence ID. Where source is accessible, trace the shipped revision through entry points, flags, permissions and tests. Cite paths and lines. Keep documented claims, code paths and observed behavior separate.
5. Seek independent reports of the same task, including contrary experiences. Trace reposts to their origin, separate sponsored material, and group by version, tier and context. Use recurring complaints to choose checks. Report sampling limits and avoid inferring prevalence from votes or anecdotes.
6. Walk the same task from defaults with equivalent permissions, plans, inputs and settings wherever authorized. Record steps, errors, workarounds and final output. Try unaided first, then check help, search and alternate entry points. Classify success after a hint as a discoverability issue. Require positive evidence of a scoped limitation for a gap. Mark inaccessible trials blocked and inconclusive searches unknown.
7. Benchmark only equivalent successful outputs. Match hardware, software environment, network, workload and cache state. Set timing boundaries and units in advance, separate cold and warm runs, alternate order and repeat. Show sample size, median, spread and failures alongside output quality. Keep unmatched observations separate, with the confounders and a fair retest. Withhold rankings and ratios where conditions differ.
8. Report the decision first, then compare each task across products with evidence, limitations and confidence per finding. Explain conflicts, state what remains unverified and name the evidence that could reverse the call.
9. Recommend what to adopt and skip for our audience, what is missing on each side, where we can exceed alternatives and what to test next. Tie each choice to an observed cost or benefit. Separate existing advantages from hypotheses and give the next test a measurable decision threshold.

### Rules

- Keep research read only. Use public or authorized evidence and synthetic inputs in nonpersistent trials. Stop at access, payment or mutation boundaries and report what they prevent.
- Take lessons about user outcomes without copying layouts, controls, wording, assets, code or logic. Leave implementation to a separate explicit request.
