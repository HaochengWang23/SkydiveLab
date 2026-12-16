import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {summarizeRun,groupRuns} from '../dist/modules/metrics.mjs';
test('real successful and empty records retain failed attempts and do not double count pointerup',async()=>{
  const good=summarizeRun(JSON.parse(await readFile('evidence/labosbench-xrd-development.json','utf8')));
  const empty=summarizeRun(JSON.parse(await readFile('evidence/labosbench-xrd-empty-check.json','utf8')));
  const [group]=groupRuns([good,empty]);
  assert.equal(group.attempts,2);assert.equal(group.success_rate,.5);assert.equal(group.check_fraction,.5);
  assert.equal(group.median_success_wall_s,good.wall_s);assert.equal(group.median_model_calls,null);
  assert.ok(good.clicks<good.input_events);assert.equal(empty.clicks,0);
  assert.equal(groupRuns([good,{...good,operator:'Another operator'}]).length,2);
  assert.equal(groupRuns([good,{...good,assistance:'No tutorial'}]).length,2);
});
test('malformed outcomes are rejected and optional telemetry is only reported when measured',async()=>{
  const raw=JSON.parse(await readFile('evidence/labosbench-eds-development.json','utf8'));
  assert.throws(()=>summarizeRun({...raw,evaluation:{...raw.evaluation,success:false}}));
  assert.equal(summarizeRun(raw).model_calls,null);
  const measured=summarizeRun({...raw,telemetry:{model_calls:[{latency_s:2,input_tokens:15,output_tokens:3},{latency_s:4,input_tokens:20,output_tokens:5}]}});
  assert.equal(measured.input_tokens,35);assert.equal(groupRuns([measured])[0].median_model_latency_s,3);
});
