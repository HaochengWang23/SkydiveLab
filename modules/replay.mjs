import {LabSession,replay} from './engine-registry.mjs?rev=20261219g';
import {benchSVG,chartSVG} from './bench.mjs?rev=20261219g';
import {t} from './i18n.mjs?rev=20261219g';
const $=id=>document.getElementById(id);
let run,states=[],index=0,time=0,total=0,playing=false,lastFrame=0;
function render(){
 const current=states[index],s=current.state,action=current.entry?.action;
 $('replay-bench').innerHTML=benchSVG(s,action?.well||action?.to||'A1').replaceAll('role="button"','role="presentation"').replaceAll('tabindex="0"','');
 $('replay-chart').innerHTML=chartSVG(s.readings.filter(r=>r.current!==false));
 $('replay-counter').textContent=`${index} / ${states.length-1} actions · ${time.toFixed(1)} / ${total} s simulated`;
 $('replay-action').textContent=current.entry?.receipt.message||t('Initial laboratory state.');
 $('replay-readings').textContent=s.readings.map(r=>`${r.well}: ${r.absorbance===null?r.status:r.absorbance.toFixed(4)+' AU'}${r.current===false?' · STALE':''}`).join(' · ')||t('No recorded readings yet.');
 $('replay-result').classList.toggle('incomplete',!s.result?.success);
 $('replay-result').textContent=s.sealed?(s.result.success?t('Recorded task passed.'):t('Recorded task incomplete.')):
    run.attempt_status==='unsubmitted'?t('Unsubmitted attempt: no submitted check result.'):
    t('Replay in progress; the recorded final result is shown only at submission.');
 if(s.sealed&&s.result.checks)$('replay-result').textContent+=' '+s.result.checks.map(c=>`${c.well}: ${c.actual_um} µM, ${c.volume_ul} µL`).join(' · ');
 $('replay-timeline').value=time;$('replay-prev').disabled=index===0;$('replay-next').disabled=index===states.length-1;
 $('replay-play').disabled=total===0;$('replay-play').textContent=t(playing?'Pause':'Play');
}
function stop(){playing=false;render();}
function seek(value){time=Math.max(0,Math.min(total,value));index=0;while(index+1<states.length&&states[index+1].state.simulation_s<=time)index++;render();}
function animate(now){
 if(!playing)return;
 const elapsed=Math.min(0.25,(now-lastFrame)/1000);lastFrame=now;
 seek(time+elapsed*Number($('replay-speed').value));
 if(time>=total){playing=false;render();return;}requestAnimationFrame(animate);
}
$('replay-play').onclick=()=>{if(playing){stop();return;}if(time>=total)seek(0);playing=true;lastFrame=performance.now();render();requestAnimationFrame(animate);};
$('replay-prev').onclick=()=>{playing=false;index=Math.max(0,index-1);time=states[index].state.simulation_s;render();};
$('replay-next').onclick=()=>{playing=false;index=Math.min(states.length-1,index+1);time=states[index].state.simulation_s;render();};
$('replay-timeline').oninput=event=>{playing=false;seek(Number(event.target.value));};
try{
 const file=new URLSearchParams(location.search).get('record')||'browser-20261218T235631-serial-r1-0c8675.json';
 if(!/^browser-[a-zA-Z0-9_-]+\.json$/.test(file))throw Error('Invalid public record filename');
 const response=await fetch('./records/'+file);if(!response.ok)throw Error('Public record unavailable');run=await response.json();
 if(!['skydive-lab/run-v1','skydive-lab/run-v2'].includes(run.schema))throw Error('Unsupported replay record');
 replay(run);
 const s=new LabSession(run.task,run.seed);states=[{state:s.observe(),entry:null}];
 for(const entry of run.actions){s.apply(entry.action);states.push({state:s.observe(),entry});}
 total=states.at(-1).state.simulation_s;
 $('replay-record').href='./records/'+file;$('replay-record').download=file;
 $('replay-version').textContent=run.trial_revision||run.version;$('replay-model').textContent=run.metadata?.model_id||'Not recorded';
 $('replay-actions').textContent=run.actions.length;$('replay-validation').textContent=t('Receipts and final result independently replayed.');
 $('replay-timeline').max=Math.max(1,total);$('replay-timeline').disabled=total===0;render();
 window.addEventListener('languagechange',render);
}catch(error){$('replay-counter').textContent='Replay unavailable: '+error.message;}
