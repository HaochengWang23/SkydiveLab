# SkydiveLab

**Scientific environments for screen-operating agents.**

SkydiveLab collects existing scientific simulation projects and connects selected tasks to a shared browser interface. It is inspired by [Awesome Skydive Robotics](https://github.com/LambdaHumanoid/Awesome-skydive-robotics).

Two adapters connect **AutoBio’s thermal cycler manipulation** and **seven LabOSBench instrument workflows**. A small independent optical-assay sandbox provides three additional browser tasks. The project directory tracks seven scientific environments.

The results page reports task completion, subtask completion, wall time and input counts. Published records currently show development checks; official Skydive trials are still to come.

[Live website](https://haochengwang23.github.io/SkydiveLab/) · [Task results](https://haochengwang23.github.io/SkydiveLab/benchmark.html) · [Source repository](https://github.com/HaochengWang23/SkydiveLab) · [Agent options and speed](docs/AGENT_OPTIONS.md)

![Original EDS instrument workbench: spectrum, sample and composition table](dist/media/eds-workbench.png)

*MyScope / LabOSBench instrument interface during a developer walkthrough.*

## Try the website

Requires Node.js 20 or newer; the static website has no npm dependencies.

```bash
npm start
# http://127.0.0.1:8765
```

Open the AutoBio workbench to watch the real simulation recording and download its reference record. Use the directory filters to inspect connected, planned and watched projects. The optical sandbox runs entirely in the browser.

For GitHub Pages or another static host, publish the contents of `dist/`. The main application uses relative links. For instrument pages under a GitHub Pages project path, build with `python3 scripts/build_instruments.py --base-path /SkydiveLab`; the builder rebases original instrument asset paths. For domain-root hosting, omit `--base-path`.

`python3 scripts/package_source.py` generates a portable source ZIP under `dist/downloads/`, excluding downloaded environments, internal handoff notes and hosting identity. The website provides this ZIP as its code download.

## Run scientific instrument tasks

```bash
python3 scripts/setup_labosbench.py --instruments xrd eds sem spm
python3 scripts/labosbench_bridge.py
# http://127.0.0.1:8767/instruments.html
```

Choose a task, name the operator and assistance, then start. Submit through the workbench and export JSON. Seven workflows cover XRD, EDS, SEM and SPM. Original LabOSBench instrument controls and subtask checkers are preserved. Source is pinned and every downloaded asset is checked against its Git blob hash.

For a static site with playable XRD and EDS pages, run `python3 scripts/build_instruments.py` after downloading those instruments, then publish `dist/` at the domain root. Browser-only runs can be exported; local adapter runs also save to `evidence/private/instruments/`. Generated third-party assets are excluded from Git and the source ZIP.

## Task results

Open `benchmark.html` to view published development records, import exported JSON and compare tasks. Imports stay in the browser. To summarize records offline:

```bash
npm run report -- evidence/labosbench-eds-development.json evidence/labosbench-xrd-development.json
```

The summary groups by task version, operator, run type and assistance. Missing model telemetry stays missing. See [metric definitions](docs/METRICS.md) for optional call logs and reporting details.

## Run the live AutoBio task

Tested on Ubuntu 20.04, Python 3.11 and MuJoCo 3.3.0 with EGL rendering. Requires a working OpenGL/EGL driver. This component runs locally; static hosting serves its reference video, not a remote MuJoCo session.

```bash
python3 scripts/setup_autobio.py
uv venv --python 3.11
uv pip install --python .venv/bin/python -r adapters/autobio/requirements.txt
.venv/bin/python scripts/autobio_bridge.py
# http://127.0.0.1:8766/native.html
```

The setup script downloads a SHA-256-checked source archive pinned to commit `08504213356cbfe9a82bcd33a43cd282945a45df`. It stores upstream files in ignored `.local/autobio/`. To use an existing download, pass `--archive /absolute/path/to/source.tar.gz`. Read the upstream terms before reusing third-party assets.

On the live page, select robot skills, inspect the updated camera, submit, then export the run. The interface exposes high-level controller skills; it does not require an agent to generate joint trajectories. The server binds only to localhost and accepts same-origin JSON mutations.

## Reproduce the evidence

```bash
npm test
npm run verify -- evidence/development-quantify-seed17.json
.venv/bin/python scripts/autobio_bridge.py --verify evidence/autobio-reference-seed17.json
# replay_match: true, native_success: true
```

Generate a fresh native reference record and video:

```bash
.venv/bin/python scripts/autobio_bridge.py \
  --reference evidence/autobio-reference-seed17.json \
  --video dist/media/autobio-reference-seed17.mp4
```

| Record | What it establishes |
| --- | --- |
| `evidence/autobio-reference-seed17.json` | Eight fixed controller actions, 21.2 simulated seconds, original checker passes at seed 17 |
| `dist/media/autobio-reference-seed17.mp4` | Frames rendered from that native controller run |
| `evidence/development-quantify-seed17.json` | Developer browser operation of the independent optical task; replayable |

**Official Skydive trials have not been recorded.** Fixed controller demonstrations and developer browser checks are not autonomous agent scores. See [the trial protocol](docs/TRIAL_PROTOCOL.md) for reporting requirements and [agent quickstart](docs/AGENT_QUICKSTART.md) for task URLs and prompts.

## Project directory

| Project | Current platform status | Official source |
| --- | --- | --- |
| LabOSBench | Seven instrument workflows connected | [Repository](https://github.com/Su-ISE-2001/LABOSBENCH) |
| SafeLab | Watching code release | [Project](https://changwinde.github.io/SafeLab/) |
| AutoBio | Thermal cycler task connected | [Repository](https://github.com/autobio-bench/AutoBio) |
| LabUtopia | Adapter planned | [Repository](https://github.com/Rui-li023/LabUtopia) |
| EmbodiedLab | Adapter planned | [Repository](https://github.com/HexaFuture/EmbodiedLab) |
| Labimus | Watching for source release; project page checked December 16, 2026 | [Project](https://labimus.github.io/) |
| LabDojo | Watching full simulator release; independent sandbox adapts public task themes | [Project repository](https://github.com/LabDojo/LabDojo) |

The maintained catalog is `dist/catalog.json`. A directory listing does not imply a successful local installation or a measured agent result. Source availability changes; each entry records its check date.

## Independent browser sandbox

- **Unknown sample:** detect saturation, dilute, measure and estimate the original concentration.
- **Serial dilution:** prepare three target concentrations with valid final volumes and readings.
- **Instrument recovery:** resolve lid interlocks or calibration faults and complete the measurement.

Liquid volume and analyte amount are conserved. The optical model uses bounded noise and saturation, not fluid dynamics. State lives in browser local storage so an interrupted visit can resume. Ground truth is hidden from the visible interface before submission, but browser code is inspectable; enforce screen-only operation through the trial protocol.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for adding projects, adapters and trial records. Original code is MIT-licensed. Upstream software and assets retain their own terms; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## 中文

这是面向 Skydive 等屏幕代理的科学场景集合与测试平台。首版接入 AutoBio 原生热循环仪关盖任务、LabOSBench 四类仪器的七个工作流，以及三个独立浏览器试验任务。结果页支持任务完成情况、步骤完成度、用时和输入次数统计，支持导入与导出运行记录。

目前还没有官方 Skydive 实测成绩。参考控制器、开发者操作和自主代理实验必须分别记录。其他项目先进入目录，再逐步接入。目标是可持续维护的小规模首发，不把目录条目冒充已完成的接入。
