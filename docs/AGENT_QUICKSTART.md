# Screen-agent quickstart

Use the same visible task interface for humans and agents. The environment does not require a proprietary agent SDK.

## Browser sandbox

Start `npm start`, then open one of these URLs:

- Unknown sample: `http://127.0.0.1:8765/?task=quantify&seed=17&view=lab#lab`
- Serial dilution: `http://127.0.0.1:8765/?task=dilution&seed=17&view=lab#lab`
- Instrument recovery: `http://127.0.0.1:8765/?task=recovery&seed=17&view=lab#lab`

Use a clean browser profile or start a new run. If an old session was restored, confirm the intended task and seed before starting the timed attempt. Record any reset. Give the operator the matching plain-text prompt in `dist/prompts/`, record the screen, then export the result. For a screen-only trial, the operator sees the rendered task interface; direct state/API/console access would change the interface level and must be reported.

The published static site supports the same relative URLs. Replace the localhost origin with the deployed site origin.

## Native AutoBio

Follow README setup, start `.venv/bin/python scripts/autobio_bridge.py`, then open `http://127.0.0.1:8766/native.html`. The mode banner must say **Live native environment**. The reference replay on a static host does not accept new simulator actions.

Give the operator `dist/prompts/autobio-thermal-cycler.txt`. Each button invokes an upstream controller skill. Declare this high-level interface in the trial report. The original task checker runs on submission; export the JSON afterward and replay it with `--verify`.

For an operator on another computer, an SSH tunnel can forward the local service without exposing the simulator publicly:

```bash
# Run on the operator's computer; replace the SSH destination.
ssh -N -L 8766:127.0.0.1:8766 ubuntu@YOUR_LINUX_HOST
# Then open http://127.0.0.1:8766/native.html on that computer.
```

## Scientific instruments

```bash
python3 scripts/setup_labosbench.py --instruments xrd eds sem spm
python3 scripts/labosbench_bridge.py
# http://127.0.0.1:8767/instruments.html?task=eds-point
```

The selector lists seven task variants. Download the matching prompt from the page. Set operator, run type and assistance before pressing Start. Then operate the original instrument controls and click Submit and check. Export the run JSON; local server records are also saved under `evidence/private/instruments/`.

Use `benchmark.html` to import and inspect task results, or `npm run report -- your-run.json` for a JSON summary. The prompt explicitly permits the upstream on-screen tutorial hints. This is a tutorial-assisted interface. Frontend checker output is recorded without claiming independent replay verification.

A static build can also serve XRD and EDS at the hosted domain root. Run `python3 scripts/build_instruments.py` after setup. Static exports are saved in the browser until downloaded.

## Report what actually ran

Use `docs/TRIAL_PROTOCOL.md`. Record actual agent, model/application version when available, task, seed, wall time, simulated time, interface level, assistance and attempts. A developer-guided reference sequence is a development check. Only label a run official Skydive when it actually used official Skydive.
