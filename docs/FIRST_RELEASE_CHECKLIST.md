# First release checklist

Review deadline: December 16, 2026, 19:30 Asia/Shanghai (earlier review target; 23:00 fallback). Prepare an accessible review website plus private GitHub repository; reviewer access is still to be confirmed.

Target: a useful, visually clear first release with a few working tasks. Repository and website remain private until the owner reopens publication.

## Required, in order

1. **Actual Skydive connection and one scientific run.** Passed through Freefall v0.4.2. Preserve the client version, prompt, recording and exported checks.
2. **Direction-button robot demonstration.** Passed bottle pickup at seed 17 with two camera views, Cartesian directions and gripper control only. Show the full original-speed recording and clearly label the accelerated preview. Report assisted grasping and pauses between commands.
3. **A small varied task set.** Original AutoBio dual-arm pipetting and thermal-cycler lid closure pass original checks. Skydive also passed one original pipette trial and an EDS point-analysis trial (4/4 selected checks). LabUtopia bottle/beaker task ports work. Labimus balance preparation remains partial and should not lead the release.
4. **A practical website.** Shared navigation, task directory, demo page, result page and in-place Chinese/English switching. Check desktop/narrow layouts and actual media/record downloads.
5. **Honest useful results.** Separate direction and skill interfaces, developer checks and agent trials. Show attempt counts, task checks, wall time and robot commands. No invented model IDs, call counts or inference latencies.
6. **Reproducible private release candidate.** Update setup and agent instructions, run tests/link checks, rebuild the portable source ZIP, inspect exclusions and push the private repository. Publish only after the owner requests reopening it.

## Can follow the first release

Original Isaac Sim LabUtopia visual runs; additional Labimus workflow steps; more seeds and agents; smoother continuous simulation and hold-to-move controls; additional scientific environments; deeper latency measurements.

## Before the first public release

Use **v0.1.0** for the first public release; internal preview iterations are not public release history. Align package version, downloadable archive name and archive root, webpage download links, release title/tag and release notes in one pass. Keep upstream client versions and source revisions unchanged. Replace review-only labels with release copy, and verify the packaged artifact after version changes. Historical private preview tags/releases should not be presented as previous public releases.

README.md and README.zh-CN.md must link to each other and describe the same tasks, measured results and setup. Keep preview hosting and GitHub synchronized. Do not add reviewer access until the owner identifies the intended reviewer/access method.
