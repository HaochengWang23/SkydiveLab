# v0.1.3 — audited EDS mapping and evaluation interfaces

The old EDS mapping task combined incompatible Point/Area branches. Its upstream Composite click classifier also incorrectly marks silicon selection instead of S7. This release retires that task, preserves seven affected attempts as audit evidence, and excludes them from agent-comparison groups. See `docs/evaluation/EDS_AUDIT_20261219.md`.

A new, separately versioned `eds-area-maps` task follows the normal Area workflow. Three original checks are combined with an explicitly labeled composite-output check; original upstream output remains unchanged. Empty and completed normal-UI controls score 0/4 and 4/4.

Twelve new prespecified Skydive trials use three repetitions per task and a 180-s budget: point analysis 3/3, Area composite 3/3, SEM acquisition 0/3, XRD acquisition 0/3. Each incomplete acquisition misses one declared check; recorded outcomes are not independent scientific-output certification. Total retained agent attempts: 50, including six selected historical demonstrations, 39 instrument attempts (seven audit-only), and five robot attempts. One infrastructure-only setup error stays separate.

The website adds a 19-s original Area-mapping recording (nine demos overall), audited comparison rows and retained audit cards. A pixel-only multi-model API runner supports Responses and compatible Chat endpoints, hidden local credential setup, bounded calls, traces and usage. Protocol tests and a mock end-to-end screen loop pass; mock runs do not count as model evaluations. Additional model results remain pending API access.

Pinned ScienceCUA construction code was inspected and installed; CLI and native runtime initialization work. A bounded construction-stage adapter and reproduction-status notes are included. No complete ScienceCUA reproduction or score is claimed.

Validation: 16 Node tests, four API/action tests, site assets and 60 indexed records. Source archives exclude credentials, private traces, browser profiles and internal report drafts. Previous release archives remain unchanged.
