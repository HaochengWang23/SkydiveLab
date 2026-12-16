# SkydiveLab — first public release draft (v0.1.0)

Scientific robot tasks, instrument workflows and recorded screen-agent trials. This is a release draft; the current repository remains private.

## Included

- Actual Skydive-service bottle-pickup trials through Freefall v0.4.2, using direction/gripper controls and, separately, robot skills.
- Main/top cameras, gripper trail, adjustable Cartesian steps and exported task results.
- Original AutoBio dual-arm pipetting and thermal-cycler tasks, with reference recordings and original checker results.
- LabUtopia bottle/beaker task ports and a partial Labimus balance-preparation workflow.
- Seven LabOSBench scientific instrument workflows and three browser experiments.
- Shared navigation, Chinese/English website, bilingual README, demo gallery, result import/export and local setup instructions.

## Measured examples

Direction-controlled bottle pickup passed at seed 17: 68 robot commands, 121.97 seconds reset-to-submit and 139.26 mm lift. A separate bottle skill-button run passed with four robot commands. Original AutoBio dual-arm pipetting also passed with eight robot commands and 14.23 simulated seconds. Thermal-cycler lid closure also passed with seven robot skills and 21.2 simulated seconds. EDS point analysis passed all four selected task checks in 7.72 seconds with six instrument clicks and visible tutorial hints. Each task/interface currently has one trial. Full original-speed recording, clearly labeled 3× preview, goal prompts and JSON records are included.

## Validation and limits

Twelve automated tests and site asset/link checks pass. Robot trials use proximity-gated grasp assistance and fixed-wrist inverse kinematics; simulation pauses between commands. Model inference/reaction latency and continuous-world realtime control are not measured. Native Isaac Sim LabUtopia visual integration remains incomplete, and the Labimus balance reference has failed checks. Original task ports and upstream environments are labeled separately.

Before publication, align all release version fields, confirm the intended public audience and rebuild the source archive. See FIRST_RELEASE_CHECKLIST.md.
