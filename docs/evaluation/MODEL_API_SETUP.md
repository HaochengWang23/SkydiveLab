# Model API setup and pixel-only evaluation

The existing Skydive service client uses its existing account session. Other models require an independently usable model API; a Codex session variable is not assumed to be an OpenAI Platform key.

For OpenAI, create a project API key in https://platform.openai.com/api-keys and check API credits/billing. API billing is separate from ChatGPT. Configure it in a terminal, without putting the key in chat, shell arguments or shell history:

```bash
python3 scripts/configure_eval_api.py
python3 scripts/configure_eval_api.py --status
```

The hidden prompt writes `.local/evaluation/providers.json` with mode 0600 in a mode-0700 directory ignored by Git. Never publish `.local/`, browser profiles or raw client traces. If `OPENAI_API_KEY` is already set, the script can use it instead of prompting. For another compatible provider use explicit `--name`, `--base-url`, `--protocol chat_completions` and `--key-env`; do not send one provider's key to another endpoint. Local endpoints can use HTTP; remote ones require HTTPS.

```bash
python3 scripts/run_api_trial.py --provider openai --model YOUR_AVAILABLE_MODEL --list-models
python3 scripts/run_api_trial.py --provider openai --model YOUR_IMAGE_INPUT_MODEL \
  --task eds-point --budget 180 --max-requests 40 --max-output-tokens 512 \
  --display 93 --port 8791 --xvfb /path/to/Xvfb --xdotool /path/to/xdotool \
  --runtime-lib /path/to/runtime/lib --ffmpeg /path/to/ffmpeg
```

Start `scripts/labosbench_bridge.py --port 8791` first. Chrome, Xvfb, xauth, xdotool and ffmpeg are explicit runtime dependencies. The evaluator owns one clean X11 display/browser profile per attempt. The tested policy receives only a 1280×900 screenshot, the task and its last 16 action/error entries. It emits one bounded JSON action per request. DOM, accessibility text, grader state and filesystem/API tools are not exposed to the policy. Guidance is an explicit optional text file with a recorded hash. This custom method is named `screen-json-v1`; it is not the provider's native computer-use product.

Every request records requested/returned model identities, provider usage and request wall time when returned. HTTP errors are categorized without exporting provider bodies or credentials. Requests are not automatically retried. Missing submission is a task failure; access/network/API failures are infrastructure errors with an unknown task outcome. Model-request limits and wall budgets are recorded; select and freeze model-specific reasoning/token settings before a comparison. Do not infer dollar cost from missing usage or pool runs with different limits.

`--validation-only` is reserved for infrastructure smoke tests. Such manifests carry `trial_kind: harness_validation` and must never enter model-success denominators. All artifacts are private until separately audited and exported. The legacy results builder currently collects only the Skydive/native cohorts; API results need their own checked collection step.

Official references: https://developers.openai.com/api/docs/quickstart and https://developers.openai.com/api/docs/guides/tools-computer-use .
