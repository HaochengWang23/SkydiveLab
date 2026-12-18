<div align="center">
  <img src="dist/mark.svg" width="48" alt="SkydivetoLab logo">
  <h1>SkydivetoLab</h1>
  <p><strong>Skydive in the science lab.</strong></p>
  <p>Scientific robot tasks, instrument workflows and recorded screen-agent trials.</p>
  <p><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>
  <p><a href="https://haochengwang23.github.io/SkydivetoLab/">Website</a> · <a href="https://haochengwang23.github.io/SkydivetoLab/demos.html">Demos</a> · <a href="docs/AGENT_QUICKSTART.md">Run an agent</a> · <a href="docs/SETUP.md">Setup guide</a></p>
  <p><sub>v0.1.1 · Open scientific task platform</sub></p>
</div>

[![Skydive dual-arm pipetting: hold the tube, aspirate and withdraw](dist/media/dual-arm-pipetting-preview.jpg)](dist/media/dual-arm-pipetting-preview.mp4)

SkydivetoLab lets screen-operating agents complete scientific tasks through the same visible controls a person uses. Choose a task, observe the cameras or instrument display, act, and export the result.

The platform currently offers **6 robot tasks**, **7 scientific instrument workflows** and **3 browser experiments**, with a shared task directory, Chinese/English interface, recorded demonstrations and a results dashboard.

The current release has **16 task entries, 11 attempted tasks and 38 actual Skydive runs**. A single-page showcase groups instrument families and opens workbenches in place. Robot previews replay logged commands at 60 fps in 10–20 seconds, omitting agent waiting; original screen recordings remain available.

The new **beaker transport** trial completes pickup, transport, placement and withdrawal and passes all four checks. [Run record](evidence/skydive-beaker-transport-seed17.json) · [Original screen recording](dist/media/skydive-beaker-transport-seed17-1x.mp4).

## December 18 evaluation update

The platform now has 16 task entries. A prospective batch adds 27 instrument attempts and 5 original AutoBio tube-transfer attempts, including failures, alongside the 6 historical selected demonstrations (38 actual agent attempts in total). One recorder setup error is logged separately and excluded from task-success denominators.

| Task | Goal only | Static procedural notes |
| --- | ---: | ---: |
| EDS point analysis | 3/3 | 3/3 |
| SEM preparation | 1/3 | 3/3 |
| XRD preparation | 3/3 | 3/3 |
| EDS elemental maps | 0/3 | 0/3 |

XRD and SEM full acquisition each have one unsuccessful goal-only attempt. One extra EDS mapping diagnostic preserves 26 clicks across 3 page-document sessions, exposing a Retake-induced checker reset. Old EDS map click counts are unavailable after reload; they are not evidence of zero agent actions. The new logger retains cross-document events. Tube transfer succeeds on 4/5 prespecified evaluation seeds (101–105); the unsubmitted fifth attempt counts as a failure. These are small exploratory batches on deterministic instrument scenes, not a model ranking or a faithful ScienceCUA reproduction.

[All results and attempt manifest](dist/research/results.json) · [Evaluation protocol and guidance](docs/EVALUATION_20261218.md) · [Tube transfer workbench](https://haochengwang23.github.io/SkydivetoLab/transfer.html)

## Watch Skydive operate a robot

Skydive has completed reagent-bottle pickup through the actual OpenAI Skydive service using the unofficial **Freefall v0.4.2** client. The direction-control run uses only XYZ movement, step-size and gripper controls. It adjusts its alignment after unsuccessful grasp attempts and submits the completed task without human intervention.

| Interface | Result | Robot commands | Reset → Submit | Bottle lift |
| --- | --- | ---: | ---: | ---: |
| Direction + gripper controls | Passed · 1 recorded trial | 68 | 121.97 s | 139.26 mm |
| Robot skill buttons | Passed · 1 recorded trial | 4 | 45.28 s | 168.61 mm |

[Full direction-control run · 1×](dist/media/skydive-direct-pick-seed17-1x.mp4) · [Preview · 3×](dist/media/skydive-direct-pick-seed17-3x.mp4) · [Run record](evidence/skydive-direct-pick-seed17.json) · [Goal prompt](dist/prompts/skydive-direct-bottle-pick.txt)

Each interface currently has one trial at seed 17. These are working demonstrations, not a stable success-rate or speed comparison. Both use proximity-gated grasp assistance and inverse kinematics; simulation pauses between commands. Wall time includes setup. See [the actual client and test conditions](docs/AGENT_OPTIONS.md).

The original **AutoBio dual-arm pipetting** task has also passed a Skydive trial: 8 robot skills, original checker passed, 14.23 simulated seconds. [Watch the original-speed run](dist/media/skydive-autobio-pipette-seed17-1x.mp4) · [Inspect the record](evidence/skydive-autobio-pipette-seed17.json). Its task wall time was not separately recorded and is left blank on the dashboard.

The original **LabOSBench EDS point-analysis** workflow also passed: all 4 selected task checks, 6 instrument clicks and 7.72 seconds from Start to Submit. [Watch the run](dist/media/skydive-eds-point-1x.mp4) · [Inspect the record](evidence/skydive-eds-point.json). This uses visible upstream tutorial hints and covers point analysis, rather than the full elemental-mapping workflow.

The original **AutoBio thermal-cycler lid-closure** task also passed: 7 robot skills plus Submit, original checker passed, 21.2 simulated seconds. [Watch the run](dist/media/skydive-autobio-thermal-seed17-1x.mp4) · [Inspect the record](evidence/skydive-autobio-thermal-seed17.json). Five featured scenes now include actual Skydive trials, with beaker transport covering pickup, placement and withdrawal.

## Explore the tasks

| Area | Available tasks | Implementation |
| --- | --- | --- |
| Robot manipulation | Dual-arm pipetting; thermal-cycler lid closure; tube rack transfer | Original AutoBio physics, controllers and task checks |
| Scientific robot manipulation | Reagent-bottle pickup; beaker transport | MuJoCo task ports using LabUtopia positional criteria |
| Weighing preparation | Balance door, weighing boat and tare | Labimus workflow subset; current reference incomplete |
| Scientific instruments | Seven SEM, XRD, EDS and SPM workflows | Original LabOSBench interfaces and frontend checks |
| Browser experiments | Unknown concentration; serial dilution; instrument recovery | Independent browser simulation |

The [project catalog](dist/catalog.json) tracks connected, planned and watched environments. A catalog entry alone does not mean a task has been integrated or tested.

## Start locally

The website requires **Node.js 20+** and has no npm dependencies.

```bash
git clone https://github.com/HaochengWang23/SkydivetoLab.git
cd SkydivetoLab
npm start
# http://127.0.0.1:8765
```

Recordings, task descriptions, results and browser experiments are available immediately. Live robot and instrument tasks require their local bridges.

For the direction-control robot workbench, use **Python 3.11**, a working EGL/OpenGL driver and `uv`:

```bash
uv venv --python 3.11
python3 scripts/setup_task_ports.py
uv pip install --python .venv/bin/python -r adapters/task-ports/requirements.txt
.venv/bin/python scripts/task_ports.py
# Keep npm start running in another terminal.
# http://127.0.0.1:8765/robots.html?task=labutopia-pick&control=direct&view=focus
```

Use the main and top cameras, choose 10/20/50 mm steps, operate the gripper, then submit and export. [Complete setup](docs/SETUP.md) covers original AutoBio tasks, scientific instruments and static hosting. [Agent quickstart](docs/AGENT_QUICKSTART.md) covers task URLs and prompts.

## Inspect the results

The results page separates agent trials, human trials and development checks. It records task checks, wall time, simulation time and robot or browser input counts. Different task versions and control interfaces stay in separate groups. Unavailable model-call, token and latency data remain blank.

```bash
npm test
npm run check:site
npm run report -- evidence/skydive-direct-pick-seed17.json
```

See [metric definitions](docs/METRICS.md), [trial protocol](docs/TRIAL_PROTOCOL.md) and [release checklist](docs/FIRST_RELEASE_CHECKLIST.md). Imported records stay in the browser unless explicitly exported or published.

## Task sources and contribution

Tasks and checks use [AutoBio](https://github.com/autobio-bench/AutoBio), [LabOSBench](https://github.com/Su-ISE-2001/LABOSBENCH), [LabUtopia](https://github.com/Rui-li023/LabUtopia) and the published [Labimus workflow](https://labimus.github.io/). Original environments, task ports and planned integrations are labeled separately.

Add tasks, adapters and recorded trials through [CONTRIBUTING.md](CONTRIBUTING.md). SkydivetoLab's original code is MIT-licensed; upstream software, assets and rendered depictions retain their own terms. See [third-party notices](THIRD_PARTY_NOTICES.md).
