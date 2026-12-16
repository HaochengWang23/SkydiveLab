<div align="center">
  <img src="dist/mark.svg" width="48" alt="SkydivetoLab 标志">
  <h1>SkydivetoLab</h1>
  <p><strong>让 Skydive 空降到实验室。</strong></p>
  <p>科学场景机器人任务、仪器操作与屏幕代理实测平台。</p>
  <p><a href="README.md">English</a> · <strong>简体中文</strong></p>
  <p><a href="https://haochengwang23.github.io/SkydivetoLab/">项目网站</a> · <a href="https://haochengwang23.github.io/SkydivetoLab/demos.html">演示</a> · <a href="docs/AGENT_QUICKSTART.md">运行代理</a> · <a href="docs/SETUP.md">安装说明</a></p>
  <p><sub>v0.1.1 · 开放科学任务平台</sub></p>
</div>

[![Skydive 烧杯抓取、搬运、放置与撤离完整任务链](dist/media/beaker-transport-preview.jpg)](dist/media/beaker-transport-preview.mp4)

SkydivetoLab 让屏幕代理使用人也能操作的界面完成科学任务：选择场景，观察相机或仪器画面，执行操作，再导出结果。

目前提供 **5 项机器人任务、7 项科学仪器流程和 3 项浏览器实验**，包含统一任务目录、中英文界面、演示录像和评测结果页。

首版现有 **15 个任务入口、5 个已实测任务、6 轮实际 Skydive 运行**。网站采用单页导航，仪器按家族分组。机器人短预览按原始指令记录以 60 帧重新渲染、省略代理等待，均控制在 10–20 秒，并保留原始实测录屏。

新增 **烧杯搬运**实测：抓取、搬运、放置、撤离后提交，4 项任务检查全部通过。[运行记录](evidence/skydive-beaker-transport-seed17.json) · [原始录屏](dist/media/skydive-beaker-transport-seed17-1x.mp4)。

## 看 Skydive 操作机器人

我们已通过非官方 **Freefall v0.4.2** 客户端接入实际 OpenAI Skydive 服务，完成试剂瓶抓取。方向控制实测只使用 XYZ 移动、步长和夹爪按钮，Skydive 自己观察画面，在多次抓空后调整位置，最终自行提交通过；运行中没有人工纠正。

| 控制方式 | 结果 | 机器人指令 | 重置至提交 | 瓶子抬升高度 |
| --- | --- | ---: | ---: | ---: |
| 方向与夹爪按钮 | 通过 · 已记录 1 轮 | 68 | 121.97 秒 | 139.26 毫米 |
| 机器人技能按钮 | 通过 · 已记录 1 轮 | 4 | 45.28 秒 | 168.61 毫米 |

[完整方向控制录像 · 原速](dist/media/skydive-direct-pick-seed17-1x.mp4) · [预览 · 3 倍速](dist/media/skydive-direct-pick-seed17-3x.mp4) · [运行记录](evidence/skydive-direct-pick-seed17.json) · [任务提示词](dist/prompts/skydive-direct-bottle-pick.txt)

每种控制方式目前各一轮，随机种子为 17，用于展示已跑通的流程，尚不能代表稳定成功率或速度对比。两种方式均使用近距离抓取辅助和逆运动学，指令间仿真暂停；实际用时包含启动准备。具体条件见[客户端与实测说明](docs/AGENT_OPTIONS.md)。

原始 **AutoBio 双臂移液**任务也已完成一轮 Skydive 实测：8 个机器人技能动作，原始检查器通过，仿真用时 14.23 秒。[观看原速录像](dist/media/skydive-autobio-pipette-seed17-1x.mp4) · [查看记录](evidence/skydive-autobio-pipette-seed17.json)。该轮没有单独记录任务实际用时，结果页相应留空。

原始 **LabOSBench EDS 点分析**流程也已实测通过：所选任务的 4 项检查全部完成，6 次仪器界面点击，从开始到提交用时 7.72 秒。[观看录像](dist/media/skydive-eds-point-1x.mp4) · [查看记录](evidence/skydive-eds-point.json)。本轮保留原界面的可见教程提示，覆盖点分析，不包含完整元素面扫描流程。

原始 **AutoBio 热循环仪关盖**任务也已实测通过：7 个机器人技能动作加提交，原始检查器通过，仿真用时 21.2 秒。[观看录像](dist/media/skydive-autobio-thermal-seed17-1x.mp4) · [查看记录](evidence/skydive-autobio-thermal-seed17.json)。五个演示场景现已包含 Skydive 实测，新增烧杯抓取、搬运、放置与撤离的完整任务链。

## 现有哪些任务

| 类别 | 可用任务 | 实现方式 |
| --- | --- | --- |
| 机器人操作 | 双臂移液、热循环仪关盖 | 原始 AutoBio 物理仿真、控制器与任务检查 |
| 科学机器人操作 | 抓取试剂瓶、搬运烧杯 | MuJoCo 任务移植，使用 LabUtopia 的位置判定条件 |
| 称量准备 | 天平门、称量舟放置与去皮 | Labimus 公开流程的准备环节；当前参考运行尚未全部通过 |
| 科学仪器 | SEM、XRD、EDS、SPM 共七项流程 | 原始 LabOSBench 界面与前端检查 |
| 浏览器实验 | 未知浓度测量、连续稀释、仪器恢复 | 独立浏览器仿真 |

[项目目录](dist/catalog.json)区分已接入、计划接入和持续关注的环境。进入目录不代表该项目已经接入或完成测评。

## 本地启动

网页需要 **Node.js 20 以上版本**，无需安装 npm 依赖。

```bash
git clone https://github.com/HaochengWang23/SkydivetoLab.git
cd SkydivetoLab
npm start
# http://127.0.0.1:8765
```

启动后即可浏览录像、任务说明和评测结果，并操作浏览器实验。实时机器人与仪器操作需要另行启动对应本机服务。

方向控制机器人工作台需要 **Python 3.11**、可用的 EGL/OpenGL 驱动与 `uv`：

```bash
uv venv --python 3.11
python3 scripts/setup_task_ports.py
uv pip install --python .venv/bin/python -r adapters/task-ports/requirements.txt
.venv/bin/python scripts/task_ports.py
# 另开终端保持 npm start 运行。
# http://127.0.0.1:8765/robots.html?task=labutopia-pick&control=direct&view=focus
```

对照主视角和俯视角，选择 10／20／50 毫米步长，控制夹爪，最后提交并导出结果。[完整安装说明](docs/SETUP.md)包含原始 AutoBio 任务、科学仪器和静态网站部署；[代理使用说明](docs/AGENT_QUICKSTART.md)包含任务入口与提示词。

## 查看测评结果

结果页分别统计代理实测、人工操作和开发检查，记录任务判定、实际用时、仿真时间与机器人／浏览器操作次数。不同任务版本和控制方式分别成组；尚未记录的模型调用、token 与延迟数据留空。

```bash
npm test
npm run check:site
npm run report -- evidence/skydive-direct-pick-seed17.json
```

可查阅[指标说明](docs/METRICS.md)、[实测规则](docs/TRIAL_PROTOCOL.md)和[首发检查清单](docs/FIRST_RELEASE_CHECKLIST.md)。导入的记录保留在当前浏览器中，不会自动公开。

## 任务来源与参与方式

任务与检查使用 [AutoBio](https://github.com/autobio-bench/AutoBio)、[LabOSBench](https://github.com/Su-ISE-2001/LABOSBENCH)、[LabUtopia](https://github.com/Rui-li023/LabUtopia) 和 [Labimus 公开流程](https://labimus.github.io/)。原始环境、任务移植和计划接入分别标明。

欢迎按照 [CONTRIBUTING.md](CONTRIBUTING.md) 增加任务、适配器与实测记录。本项目原创代码采用 MIT 许可证，上游软件、资产及渲染内容保留各自使用条款，详见[第三方说明](THIRD_PARTY_NOTICES.md)。
