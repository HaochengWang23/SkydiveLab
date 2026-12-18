# ScienceCUA transfer status — 2026-12-19

Audited upstream: https://github.com/DeepAutonomy-AI/ScienceCUA at `5abfe956dcc7030556896d21f0c3a26442fb0e4b` (MIT).

The release contains a Resource-to-Skill PDF/HTML construction application and the 168-task ScienceBoard-Verified VM suite. The construction app supports Responses and compatible Chat APIs. It was installed in an isolated Python 3.11 environment here; CLI startup and the native DeepSeek Harness runtime initialization succeeded without a model invocation. No skill-generation model call has been made yet; an independently usable model API remains an access prerequisite. The VM suite requires its companion VMware image; it is a different evaluation setting from the current browser/robot platform.

`run_sciencecua_construction.py` invokes the pinned construction CLI using a source PDF/HTML, a specified model and locally stored credentials. It records the source hash, model, settings, wall budget and pipeline status. Generation is not a benchmark attempt. Audit the exported Skills/References, preserve their source citations and freeze the library hash before evaluating.

A valid method transfer still needs a specified skill retrieval/execution policy and, for the complete paper method, verified execution-guided evolution on development tasks followed by a frozen test library. We have not located a complete released evolution runner in the inspected Python code; this is a release-audit limitation, not a claim that the paper method lacks that component. The existing hand-written notes are an exploratory documentation baseline, not ScienceCUA results. No numerical ScienceCUA score is currently reported.

Suggested order: configure a usable tool-calling API; construct skills from pinned public software manuals without grader code; validate retrieval and execution on declared development tasks; freeze the library and all settings; evaluate every prespecified repetition with the same model/interface/budget as the goal-only baseline. Repeated deterministic scenes are not a held-out scene-generalization study. Tasks already inspected during this project must not be retroactively called unseen.
