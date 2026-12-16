# Agent options and speed

Checked on December 16, 2026. These are integration candidates, not agents behind the published developer records.

## Keep the task layer separate

SkydiveLab supplies scientific interfaces, task prompts, checker output and run records. It currently does not change the agent inference or desktop-control implementation. This makes retaining an upstream agent's speed plausible, but does not establish an actual latency result. Model service, screen capture, network, desktop input and instrument waiting can each affect wall time.

Official OpenAI documentation describes Skydive as observing live screen video and microphone audio in voice mode, with actions possible while the user is speaking: [official guide](https://learn.chatgpt.com/docs/features/skydive).

## Candidates

| Candidate | What the upstream project describes | First-release use |
| --- | --- | --- |
| [colonelpanic8/freefall](https://github.com/colonelpanic8/freefall) | Unofficial Rust client for the actual Skydive WebRTC protocol, with Linux/Windows/Android support. Requires an account with Skydive access; service is undocumented. | First candidate for testing the original realtime service on Linux. Release v0.4.2 failed to load on this Ubuntu 20.04 host: missing PipeWire library and GLIBC 2.35 required versus host 2.31. Account access is not verified. |
| [saadkamal/opensky](https://github.com/saadkamal/opensky) | Cross-platform desktop app with several providers; Gemini Live supports ongoing audio and screen updates. Its own timings use different start/end points from official Skydive. | Backup agent if original Skydive access is unavailable; requires a suitable configured provider. |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | A separate, same-name project: model-independent planner/decider/executor design, focused on macOS, Linux/Windows previews. | Architecture reference. Its available Linux package did not run on this Ubuntu 20.04 host during the earlier probe. |
| [icodehq/icode-dive](https://github.com/icodehq/icode-dive) | Cross-platform Go/Electron agent with generic model endpoints and local run logs. The documented control loop uses screenshots per step. | Useful for a basic runnable agent, without assuming official realtime speed. |
| [nafisfaysal/OpenSkydive](https://github.com/nafisfaysal/OpenSkydive) | macOS alternative with local models and a label-matching route. Its fast label route and model-planned route have different timing. | Lower priority while no Mac is available. |

Project descriptions above are upstream claims, not our performance validation. Similar names do not mean shared code or equivalent capability. An open client for the real Skydive service still needs service access; open client code does not make the model weights or service open-source.

## Measure two things

1. **Agent response:** time from a declared visible screen change to the first relevant input. Keep a recording and the timing source. A model API round-trip is a different measurement and must have its own label.
2. **Scientific task:** original required checks passed, complete wall time, input counts and interventions. Instrument scanning, animations and robot motions remain in total wall time.

Use the same task version and initial condition when comparing operators. Record load/setup separately when claiming reaction speed. Keep failures and waits visible. The first release can focus on actual task demonstrations and add measured latency once a real operator is connected.

## Practical order

Finish the public task platform, then check the Linux realtime client in an isolated session. Verify compatibility and account access before attempting a scientific task. If that route cannot be made usable quickly, configure Opensky with an available provider. Do not rebuild a desktop agent from scratch for this release.

## Shared client check

The verified v0.4.2 archive loaded no live session: `--version` exited at the dynamic loader. `readelf` confirms a GLIBC 2.35 requirement. Installing PipeWire alone would not resolve the host mismatch. See [machine-readable result](../evidence/freefall-linux-compatibility.json). The next client check should reuse an isolated compatible runtime with the parallel G1-D project, rather than duplicate an installation or change the host libraries.

For shared reports keep `metadata.operator`, `trial_kind`, `assistance` and `official_skydive`; add `client`, `client_version` and the actual `model`/`service` when known. Robot command counts and browser clicks remain separate quantities. Action gaps are not model inference time.
