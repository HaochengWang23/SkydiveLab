# Third-party notices

The MIT license in this repository applies to original SkydiveLab code and documentation. It does not relicense third-party software, instrument/robot assets, rendered depictions or linked research projects.

## AutoBio

The native adapter uses [autobio-bench/AutoBio](https://github.com/autobio-bench/AutoBio), pinned to `08504213356cbfe9a82bcd33a43cd282945a45df`. The original scene, robot/instrument assets, controllers and task checker belong to their respective upstream authors. Source downloads are kept outside version control in `.local/autobio/`; this repository does not vendor them. The demonstration video is rendered from that upstream scene and is distributed as attributed demonstration material, not as a newly MIT-licensed asset. Check upstream asset terms before any further redistribution.

Reference: [AutoBio paper](https://arxiv.org/abs/2505.14030). Dependencies (including MuJoCo, JAX, toppra, NumPy and imageio-ffmpeg) retain their respective licenses.

## LabOSBench and MyScope

The instrument adapter uses [LabOSBench](https://github.com/Su-ISE-2001/LABOSBENCH), pinned to `1ce7e1bf49f8947d2b91142e573ce6ca653aea63`. Downloaded source is kept under ignored `.local/labosbench/`. Optional static builds copy the selected instrument pages into ignored `dist/static/` with their original notices. These assets are excluded from the portable source ZIP.

Instrument simulations include MyScope material by Andres Vasquez / Microscopy Australia, with CC BY 4.0 notices in the source files. Original notices and attribution are preserved. LabOSBench checker and other upstream code remain subject to their own upstream terms. SkydiveLab adds a workbench and record export; it does not claim authorship of these simulations.

## Project references

[Awesome Skydive Robotics](https://github.com/LambdaHumanoid/Awesome-skydive-robotics) informs the collection format. [LabDojo](https://github.com/LabDojo/LabDojo) informs public task themes for the independent optical sandbox; no private simulator or official LabDojo grading code is included. [Freefall](https://github.com/walidboulanouar/freefall) is an architectural reference, not the operator behind the supplied records.

LabUtopia, EmbodiedLab and Labimus are linked project references; their source or assets are not included in this repository. Listing or linking a project does not imply endorsement or affiliation. SkydiveLab is an independent project and is not affiliated with OpenAI or the listed projects.

## Website fonts

The website requests DM Sans and Space Grotesk through Google Fonts; system fonts are used if the request fails. The fonts retain their upstream open font licenses. No font files are copied into this repository.
