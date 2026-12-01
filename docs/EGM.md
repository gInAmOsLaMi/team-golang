# Bounded EGM workflow

Use EGM to test a design before implementation and to resolve findings without an open-ended review loop. The bundle loads the local `repo/opencode-egm` package, and `make check` validates its installed dependency tree.

## One review

Choose the smallest suitable flow:

- Interactive review when the maintainer wants checkpoints after stages.
- Consolidated report when the full flow should run without stopping.
- Feature-spec-only review when implementation details are out of scope.
- Implementation-readiness review when the detailed plan is the target.

`egm-review` owns intake, semantic split discovery, preset selection, reviewer delegation, and report layout. `egm-design` supplies the adversarial design critique. Use other EGM personas only when their lens is needed. At most two agents run concurrently.

Write reports in the project rather than dumping them into chat. Every question gate uses the question tool with exactly one question and action-oriented options.

## One resolve

Run `egm-resolve` on the review findings. Classify each item:

- `CONTEST` when the finding is inaccurate and project evidence disproves it.
- `ESCALATE` when the finding needs maintainer knowledge outside the available evidence.
- `PROPOSE FIX` when the finding is valid and the correction is precise.
- `DECLINE` for a nit that does not warrant a change.

Do not change severity during resolution. A contest must cite evidence available to the reviewer. Do not add context solely to satisfy a zero-context reviewer; add it when the document's human reader needs it. Do not contest a genuine comprehension gap.

Write `goldfish_review_report.md` with the target, scope, findings, categories, justification, and proposed edits. Apply only accepted `PROPOSE FIX` changes, then reread the target and mark the report resolved with counts and remaining issues.

## Implementation gate

Before coding, the resolved contract must name:

- exact files and package boundaries
- public types and function signatures
- validation and error behavior
- lifecycle, concurrency, and resource ownership where relevant
- independent vectors and fixtures
- explicit exclusions
- focused test names and counterfactuals

If these details remain unresolved, run a bounded spike or escalate the decision. Do not ask the implementer to invent the design silently.
