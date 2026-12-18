"""Public exporter privacy and unsubmitted timing boundaries; no model calls."""
import json
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from publish_browser_results import public_record

class BrowserExportChecks(unittest.TestCase):
    def test_export_whitelists_fields_and_never_invents_unknown_tokens(self):
        raw={'schema':'skydive-lab/run-v1','version':'0.1.0','task':'quantify','seed':301,'actions':[],
             'result':None,'private_debug':'private local path',
             'metadata':{'operator':'private session tag','elapsed_wall_s':99,'account_email':'private@example.invalid'},
             'telemetry':{'model_calls':[{'latency_s':2,'input_tokens':None,'output_tokens':None,'raw_text':'private model response','model_returned':None}]}}
        attempt={'attempt_id':'test-unique','agent_method':'screen-json','model_requested':'requested-test','status':'unsubmitted','guidance':'goal-only'}
        result=public_record(raw,attempt,'test-engine-hash');encoded=json.dumps(result)
        for value in ['private local path','private session tag','private@example.invalid','private model response']:
            self.assertNotIn(value,encoded)
        self.assertIsNone(result['metadata']['elapsed_wall_s']);self.assertIsNone(result['telemetry']['model_calls'][0]['input_tokens'])
        self.assertEqual(result['attempt_status'],'unsubmitted');self.assertFalse(result['metadata']['official_skydive'])
        self.assertEqual(raw['metadata']['operator'],'private session tag')

if __name__=='__main__':unittest.main()
