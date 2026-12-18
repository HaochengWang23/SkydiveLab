"""Audit a frozen model matrix; publish only explicit, complete attempt coverage.

Only whitelisted manifest fields, reviewed instrument records and numerical call
telemetry are exported. Screenshots, policy text, raw server events, account data,
credentials and browser profiles remain private. Infrastructure outcomes are null.
"""
import argparse
from collections import defaultdict
import hashlib
import itertools
import json
from pathlib import Path
import re
import statistics

from build_research import wilson

ROOT=Path(__file__).resolve().parents[1]


def median(values):
    return statistics.median(values) if values else None


def collect(cohort):
    if not re.fullmatch(r'[a-zA-Z0-9_-]+',cohort):raise ValueError('Invalid cohort')
    plan=json.loads((ROOT/'docs/evaluation'/f'{cohort}.json').read_text())
    expected=set(itertools.product(plan['models'],plan['tasks'],plan['repeats']))
    attempts=[];records={};seen=set();running=[]
    for file in sorted((ROOT/'evidence/private/api-batch').glob('*/attempt.json')):
        raw=json.loads(file.read_text())
        if raw.get('cohort')!=cohort:continue
        cell=(raw['model_requested'],raw['task_id'],raw['repeat'])
        if cell not in expected:raise ValueError('Attempt outside frozen matrix')
        if cell in seen:raise ValueError('Repeated matrix cell requires explicit audit')
        seen.add(cell)
        if raw['status'] in ['starting','running']:running.append(raw['attempt_id']);continue
        if raw.get('trial_kind')!='agent_trial':raise ValueError('Non-evaluation attempt in matrix')
        if raw.get('harness_sha256')!=plan['implementation_sha256']['scripts/run_api_trial.py']:
            raise ValueError('Runner differs from frozen implementation')
        row={k:raw.get(k) for k in ['attempt_id','task_id','repeat','model_requested','provider',
             'agent_method','cohort','task_revision','budget_s','max_requests','max_output_tokens',
             'reasoning_effort','conversation_history','input_driver','status','outcome','requests',
             'agent_wall_s','session_wall_s','stop_reason','error_kind','http_status']}
        if raw['status']=='infrastructure_error':
            if raw['outcome'] is not None:raise ValueError('Infrastructure failure has invented outcome')
        elif raw['status'] not in ['submitted','unsubmitted'] or type(raw['outcome']) is not bool:
            raise ValueError('Unsupported completed attempt status')
        trace=file.parent/'trace.jsonl'
        calls=[json.loads(line) for line in trace.read_text().splitlines()] if trace.exists() else []
        row['completed_policy_calls']=len(calls)
        row['invalid_action_responses']=sum('action_error' in c for c in calls)
        row['median_completed_call_s']=median([c['request_wall_s'] for c in calls])
        row['reported_input_tokens']=sum((c.get('usage',{}).get('input_tokens') or 0) for c in calls) if calls else None
        row['reported_output_tokens']=sum((c.get('usage',{}).get('output_tokens') or 0) for c in calls) if calls else None
        row['usage_complete']=len(calls)==raw['requests'] and all(
            c.get('usage',{}).get('input_tokens') is not None and c.get('usage',{}).get('output_tokens') is not None for c in calls)
        row['record_url']=None;row['submitted_wall_s']=None;row['check_fraction']=None
        if raw.get('record'):
            if raw['record']!='record.json':raise ValueError('Unexpected record filename')
            record=json.loads((file.parent/'record.json').read_text())
            if record['task_id']!=raw['task_id'] or record['evaluation']['success']!=raw['outcome']:
                raise ValueError('Record and manifest disagree')
            record['metadata']['operator']=raw['agent_method']+' / '+raw['model_requested']
            name='model-'+raw['attempt_id']+'.json';encoded=json.dumps(record,indent=2,ensure_ascii=False)+'\n'
            records[name]=encoded;row['record_url']='./records/'+name
            row['record_sha256']=hashlib.sha256(encoded.encode()).hexdigest()
            row['submitted_wall_s']=record['wall_s']
            row['check_fraction']=len(record['evaluation']['passed'])/len(record['evaluation']['required'])
        attempts.append(row)
    groups=defaultdict(list)
    for row in attempts:groups[(row['model_requested'],row['task_id'],row['agent_method'])].append(row)
    summaries=[]
    for (model,task,method),rows in groups.items():
        valid=[r for r in rows if r['status']!='infrastructure_error'];k=sum(r['outcome'] is True for r in valid);n=len(valid)
        summaries.append({'model_requested':model,'task_id':task,'agent_method':method,
            'attempted_cells':len(rows),'scored_attempts':n,'successes':k,
            'infrastructure_errors':len(rows)-n,'success_rate':k/n if n else None,'wilson95':wilson(k,n),
            'median_submitted_wall_s':median([r['submitted_wall_s'] for r in valid if r['submitted_wall_s'] is not None]),
            'submitted_time_n':sum(r['submitted_wall_s'] is not None for r in valid),
            'median_observed_agent_wall_s':median([r['agent_wall_s'] for r in valid if r['agent_wall_s'] is not None])})
    data={'schema':'skydivetolab.model-comparison.v1','cohort':cohort,'planned_cells':len(expected),
        'completed_cells':len(attempts),'running_attempts':running,'not_started_cells':len(expected-seen),
        'complete':len(attempts)==len(expected) and not running,'attempts':attempts,'groups':summaries,
        'limitations':['Requested CLI model IDs are not independently verified internal model identities.',
            'Persistent CLI method is distinct from an API backbone comparison; output-token limit is not enforced.',
            'Completed policy calls do not count hidden app-server HTTP retries; incomplete usage is not total billed usage.',
            'Infrastructure errors have unknown task outcomes and are excluded from scored denominators.',
            'Instrument checks measure declared interactions, not independently certified scientific output.']}
    return data,records


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--cohort',required=True)
    p.add_argument('--publish',action='store_true');args=p.parse_args();data,records=collect(args.cohort)
    private=ROOT/'research'/f'{args.cohort}-results.json';private.write_text(json.dumps(data,indent=2)+'\n')
    if args.publish:
        if not data['complete']:p.error('Matrix incomplete; private snapshot saved, no publication')
        manifest=ROOT/'dist/records/index.json';index=json.loads(manifest.read_text())
        for name,encoded in records.items():
            (ROOT/'dist/records'/name).write_text(encoded);(ROOT/'evidence'/name).write_text(encoded)
            if './records/'+name not in index['records']:index['records'].append('./records/'+name)
        manifest.write_text(json.dumps(index,indent=2)+'\n')
        (ROOT/'dist/research'/f'{args.cohort}.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({k:data[k] for k in ['cohort','planned_cells','completed_cells','not_started_cells','complete']}))


if __name__=='__main__':main()
