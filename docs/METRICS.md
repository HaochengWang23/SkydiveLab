# Task metrics

The first results page compares tasks. It does not require multiple model providers.

| Metric | Definition |
| --- | --- |
| Completion | All selected required upstream subtask checks passed |
| Success rate | Completed attempts / all submitted attempts in the group; always show sample count |
| Steps complete | Mean of each attempt's passed required checks / required checks |
| Wall time | Seconds from pressing Start to receiving the submitted checker output, including loading, waits and thinking |
| Clicks | Trusted browser `click` events inside the instrument iframe |
| Keydowns | Trusted browser `keydown` events inside the instrument iframe |
| Input events | All logged click, pointerup, change and keydown events; not agent decisions |
| Model calls | Number of actual calls in the optional model call log |
| Model latency | Median logged call latency, when every call supplies it |
| Tokens | Provider-reported input/output tokens, when every call supplies them |

`npm run report -- run1.json run2.json` emits per-run metrics and groups. The browser results page uses the same implementation. Groups keep task ID, upstream commit, operator, trial kind, official Skydive flag and assistance separate. Time summaries include failed attempts and also emit a separate successful-attempt median. Do not rank times across different tasks as agent speed.

## Existing records

The four published LabOSBench records are developer checks: EDS point analysis, SEM preparation, XRD preparation and an empty XRD attempt proving the checker resets. They include DOM-assisted development and source context. Their wall times include unrelated development pauses. They establish that these workbench paths function; they are not official Skydive trials or model comparisons.

The instrument frontend supplies the checker report. Records are browser-reported, not independently replay-verified. AutoBio reference-controller and optical sandbox records have different schemas and verification paths; they are not silently merged into this table.

## Add a run

1. Select an instrument task. Set operator, run type (`development`, `agent_trial`, `human_trial`) and assistance before Start.
2. Operate and submit. Export the original JSON. Keep failed attempts too.
3. Open `benchmark.html` and import one or more files. Imports stay in memory in that browser tab. Reload restores only the published set. Export the summary to retain the comparison.
4. To publish a record, copy the reviewed original JSON into `dist/records/` and add its relative URL to `dist/records/index.json`.

The default instrument export has `metadata.official_skydive: false`. Only set this true in an annotated copy when an actual official Skydive run has been recorded. Preserve the original export and record the application/model version and recording location. Do not relabel developer runs.

## Optional model log

An operator harness can append telemetry to an annotated copy of the exported run. Leave unmeasured fields absent. Do not infer model calls from browser events or estimate token counts from time.

```json
{
  "telemetry": {
    "model_calls": [
      {"latency_s": 1.24, "input_tokens": 1200, "output_tokens": 80}
    ]
  }
}
```

This is a format example, not measured data. Real telemetry should retain the provider/model/version and raw call log outside the public record if it contains sensitive prompts. API cost can be added after the provider, usage and applicable pricing are known; this release does not invent a cost estimate.

## References

[OSWorld-Human](https://github.com/WukLab/osworld-human) is an efficiency-focused computer-use benchmark. [RoboDive](https://github.com/OpenDCAI/Robodive) publishes task success and execution-time comparisons alongside demonstrations. These inform our choice of simple metrics; SkydiveLab does not reproduce their reported results.
