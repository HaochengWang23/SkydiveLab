# First release draft

## One sentence

SkydiveLab: scientific environments and task records for screen-operating agents.

## Short Chinese announcement

我们把科学实验场景接到了屏幕代理面前。

SkydiveLab 首版收录 7 个科学仿真项目，接入 AutoBio 热循环仪操作，以及 LabOSBench 的 XRD、EDS、SEM、SPM 共 7 个仪器工作流。你可以从网页选择任务，操作原始界面，提交判分，导出运行记录。

它还带了一个小型结果页：按任务看完成情况、步骤完成度、用时和点击/键盘输入次数。先从几个能跑的任务开始，持续增加场景和代理实测。

当前公开数据是开发验证和参考控制器演示。官方 Skydive 实测将在录制后补充。

## A 30-second demo cut

| Time | Picture | Caption |
| --- | --- | --- |
| 0–4 s | Homepage and project cards | Science through the screen |
| 4–10 s | Existing AutoBio native simulation recording | Operate a thermal cycler in a robot simulation |
| 10–21 s | EDS point selection, labelled spectrum, composition table | Run original scientific instrument workflows |
| 21–27 s | Submit checks, download JSON, results table | Every task leaves a record |
| 27–30 s | Project title and real published links | More science tasks. Open contributions. |

Label the instrument footage as a developer walkthrough and the AutoBio recording as a reference controller. Replace these labels only when the corresponding genuine agent recordings exist. Do not add a model/Skydive logo to suggest a run used that operator before it did.

## Release contents already implemented

- Project directory with source links and integration status.
- Two environment adapters, eleven task entries in total.
- AutoBio native reference recording and original-checker result.
- Original LabOSBench instrument controls with task selection and JSON export.
- Task results dashboard, JSON import and offline summarizer.
- Portable source ZIP, setup commands and attribution.

## Still needed before announcing an agent result

- Actual operator recording and its original exported run.
- Public repository: https://github.com/HaochengWang23/SkydiveLab (initial source release).
- Replace local/private preview links with the final public URLs in the announcement.

This is a draft for review, not a post that has been sent or published on social media.
