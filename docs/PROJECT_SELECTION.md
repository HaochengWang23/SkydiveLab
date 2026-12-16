# 首发选型与执行安排

核查日期：2026-12-16（北京时间）。目标：2026-12-18 周五早上发布可持续维护的科学场景屏幕代理测试平台。暂名 SkydiveLab。

## 产品

提供项目目录、少量可运行的上游任务、实际操作录像、任务提示词和运行记录。首版以原生科学环境为主；现有三个独立浏览器任务作为补充。每个项目分别标注已收录、已接入和已有代理实测。

## 首批项目

| 项目 | 已核实的公开状态 | 接入决定 |
| --- | --- | --- |
| AutoBio | 原生 MuJoCo 场景、控制器、任务检查器公开；本地热循环仪任务已接通 | 第一优先，先获得实际屏幕代理运行记录；再选一项有有效判分的任务扩展 |
| LabOSBench | 仓库包含八种仪器的浏览器模拟器和子任务评测脚本；模拟器部分文件使用 Git LFS | 第二优先，先试运行一个仪器，再接两三个短任务；尚未本地安装验证 |
| LabUtopia | 源码和任务配置公开，包含抓取、放置、倾倒、搅拌等；文档要求 Isaac Sim 5.1、Python 3.11，Ubuntu 24.04 为测试环境 | 首发重点候选，环境可跑通则接一个短任务；安装不阻塞前两项发布 |
| EmbodiedLab | Apache-2.0；35 个实验；原生 T0/T1 接口；文档要求 Isaac Sim 6.0.1、Docker，测试 GPU 为 24GB RTX 4090 | 收录并作为后续重点接入对象；当前机器是 8GB RTX 4060 Laptop，不把整套安装列为首发必需 |
| Labimus | 论文和项目页公开；本轮仓库检索仅找到官网仓库，未发现完整模拟器发布入口 | 收录、跟踪代码发布；不标成已接入 |
| LabDojo | README 明确注明核心代码待发布；任务描述、文档与交互回放公开 | 收录、参考任务设计；等待原生接入条件 |
| SafeLab | ICML 2026 论文及官网公开；官网标注 GitHub/Hugging Face releasing soon | 收录、跟踪发布 |

## 如何接代理

统一的浏览器入口显示任务说明、场景相机或仪器页面、操作面板和当前反馈。代理通过可见界面作出操作，后端转给上游环境并取回新画面；尽量保留上游判分。无需训练新模型。

机器人场景先支持明确标注的高层技能操作；后续可扩展相对位移、转腕、夹爪控制。不同操作粒度分别报告，避免把熟练控制器提供的能力算成代理能力。

官方 Skydive 的 Mac 当前不可用。先验证 Freefall 的 Linux 预览版；其 v0.2.0 发布包含 Linux x86_64 AppImage，但本机尚未验证。若客户端耗时过长，换现成的截图与鼠标键盘代理，继续使用同一任务页面。运行记录注明实际代理，官方 Skydive 后续使用同一入口补测。

## 首发交付目标

- 项目目录：上述来源、任务范围、接入状态和演示入口。
- 至少一个原生科学环境可运行；争取两个来源的三至五个短任务。
- 两至三个实际代理演示，成功或失败均可，记录尝试次数、耗时、是否人工干预和上游结果。
- 一段 60–90 秒总览录像、可复制的任务提示词、启动说明与贡献入口。
- GitHub 开源仓库及展示网页；当前本地候选版本不等于已经公开开源。

## 倒排

| 时间（北京时间） | 可检查的结果 |
| --- | --- |
| 周三 12 月 16 日 | 复用现有站点与 AutoBio；试运行 LabOSBench 首个仪器；打通替代代理，得到第一份真实代理记录 |
| 周四 12 月 17 日上午 | 达到三至五个短任务的目标；若第二套环境安装受阻，先发布可运行部分；争取接入 LabUtopia 一个任务 |
| 周四 12 月 17 日下午至晚间 | 录制演示，整理运行记录、README、网页入口和独立安装检查，准备发布候选 |
| 周五 12 月 18 日早上 | 公开仓库、展示站、演示录像与使用说明，随后持续收录和接入 |

## 本轮已实际核验

- 现有 `npm test`：6 项通过。
- `npm run check:site`：当前 5 项目录记录及静态资源检查通过。
- 独立光学任务开发记录：重放一致，任务通过。
- AutoBio 参考控制器记录：`replay_match: true`、`native_success: true`。
- 上述检查不构成自主代理或官方 Skydive 成绩。

## 来源

- 细粒度机器人操作面板：https://github.com/MuQY1818/Skydive-Robot-Use
- 远程仿真、桌面操作与回放：https://github.com/by-luckk/skydive-robot-harness
- AutoBio：https://github.com/autobio-bench/AutoBio
- LabOSBench：https://github.com/Su-ISE-2001/LABOSBENCH
- LabUtopia：https://github.com/Rui-li023/LabUtopia
- EmbodiedLab：https://github.com/HexaFuture/EmbodiedLab
- Labimus：https://labimus.github.io/
- LabDojo：https://github.com/LabDojo/LabDojo
- SafeLab：https://changwinde.github.io/SafeLab/
- Freefall：https://github.com/walidboulanouar/freefall/releases/tag/v0.2.0
- 官方 Skydive 使用说明：https://learn.chatgpt.com/docs/features/skydive

## 12 月 16 日机器人扩展

LabUtopia 抓瓶、搬运烧杯两个 MuJoCo 任务移植已跑通；Labimus 天平准备任务移植可运行，参考序列尚未通过去皮，失败记录保留。源码、场景、控制器是否原生必须按实际记录。LabUtopia 的 Isaac Sim 5.1 在启智服务器独立环境试装中，不把安装状态当成任务成功。


## December 16 execution update

Actual Skydive-service access through Freefall v0.4.2 is verified and one screen-only skill-button bottle pickup passed. AutoBio original dual-arm pipetting also passes its original stateful checker; it supplies a distinct scientific manipulation demonstration. A separate Cartesian-direction interface now exposes two camera views and an actual gripper trail, with high-level task skills disabled by the backend.

Isaac Sim 5.1 installed on the current GPU server. SimulationApp starts and a World completes 20 physics steps. Original LabUtopia source plus selected scene assets were downloaded and checked at the pinned revision. Camera rendering and an original LabUtopia task have not passed yet; driver/library issues remain. This path is deferred behind already runnable demonstrations.
