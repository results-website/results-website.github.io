'use strict';

let repairRequest = 0;
let repairIndex;

async function readRepairJson(path) {
  const response = await fetch(path);
  if (!response.ok) throw Error('The repair experiment could not be loaded.');
  return response.json();
}

function repairDetails(record, requestedAttempt) {
  const node = id => document.getElementById(id);
  const select = node('repairStage');
  const stages = [
    {label: 'Final selection', code: record.final_source, assessment: record.final_assessment, reason: record.stop},
    {label: 'First draft used for comparison', code: record.initial_source, assessment: record.initial_assessment, reason: record.initial_origin}
  ];
  if (record.draft_candidate !== record.initial_source) {
    stages.push({label: 'First proposal before validation', code: record.draft_candidate, reason: record.draft_reason});
  }
  for (const step of record.rounds) {
    stages.push({attempt: step.number, label: 'Repair attempt ' + step.number, code: step.code, assessment: step.assessment, reason: step.decision + '. ' + step.reason});
  }
  select.replaceChildren(...stages.map((s, i) => new Option(s.label, i)));
  function renderStage() {
    const stage = stages[select.selectedIndex];
    const code = record.programs[stage.code];
    const mark = stage.assessment;
    node('stageDecision').textContent = stage.reason + (code ? ' · ' + code.layouts.filter(x=>x.ok).length + '/2 execution layouts passed.' : '');
    setPanelCode(node('repairSource'), code?.source, 'No compiled program for this version.');
    node('repairAccount').textContent = mark?.account || 'No code-only reading for this version.';
    const facts = node('repairFacts');
    facts.replaceChildren();
    for (const f of record.facts) {
      const li = document.createElement('li');
      const m = mark?.facts.find(row=>row.id === f.id);
      li.textContent = f.text + ' — ' + (m ? m.status + '. ' + m.reason : 'Unscored.');
      facts.append(li);
    }
    for (const text of mark?.extras || []) {
      const li = document.createElement('li');
      li.textContent = 'Extra action reported by the comparison model — ' + text;
      facts.append(li);
    }
  }
  const requested = stages.findIndex(s=>s.attempt === Number(requestedAttempt));
  if (requested >= 0) select.selectedIndex = requested;
  select.onchange = () => {
    renderStage();
    const url = new URL(location.href);
    const attempt = stages[select.selectedIndex].attempt;
    if (attempt) url.searchParams.set('attempt',attempt);
    else url.searchParams.delete('attempt');
    history.replaceState(null,'',url);
  };
  renderStage();
  const history = node('repairHistory');
  history.replaceChildren();
  for (const step of record.rounds) {
    const li = document.createElement('li');
    const rejectedChecks = (record.programs[step.code]?.layouts || []).flatMap(x => x.error ? [x.error] : x.checks.filter(pair => !pair[1]).map(pair => pair[0]));
    li.textContent = [step.decision, step.reason, step.visual_guard, [...new Set(rejectedChecks)].join(', ')].filter(Boolean).join(' · ');
    history.append(li);
  }
  node('repairHistoryPanel').hidden = !record.rounds.length;
  for (const id of ['repairHistoryPanel','repairFactsPanel','repairAccountPanel']) node(id).open = false;
  node('repairReviewPanel').hidden = !record.review;
  node('repairReview').textContent = record.review ? record.review.outcome + ' · ' + record.review.note : '';
  node('repairMetrics').textContent = 'Model checklist · first draft ' + record.initial_yes + '/' + record.facts.length + ' · final ' + record.final_yes + '/' + record.facts.length + '. Accepted edits: ' + record.accepted + ' of ' + record.attempts + ' attempts.';
}

async function displayNarrationRepair(id, title, requestedAttempt) {
  const node = id => document.getElementById(id);
  const request = ++repairRequest;
  node('repairContent').hidden = true;
  node('repairStatus').textContent = 'Loading the program and its blind reading…';
  const path = 'repair/clips/'+id+'.json';
  try {
    repairIndex ||= readRepairJson('repair/index.json').catch(error => { repairIndex = null; throw error; });
    const [index, record] = await Promise.all([repairIndex, readRepairJson(path)]);
    if (request !== repairRequest) return;
    const rows = index.clips;
    const total = key => rows.reduce((n,row)=>n+Number(row[key]),0);
    node('repairOverview').textContent = 'Across '+rows.length+' recordings, '+total('initial')+' had a validated first draft and '+total('final')+' finished with a program. The loop selected '+total('accepted')+' edits. Model-rated fact coverage went from '+total('initial_yes')+' to '+total('final_yes')+' of '+total('facts')+'. Missing programs receive zero covered facts.';
    if (rows.every(row => row.visual_outcome)) {
      const existing = rows.filter(row=>row.initial && row.changed);
      const recovered = rows.filter(row=>!row.initial && row.final);
      node('repairOverview').textContent += ' Visual review covered all '+rows.length+' clips, including '+existing.length+' revised first drafts and '+recovered.length+' programs recovered from missing drafts.';
      node('repairOverview').textContent += ' I judged '+rows.filter(row=>row.visual_outcome==='Main flow matches').length+' final programs to capture the main flow, '+rows.filter(row=>row.visual_outcome==='Partial flow').length+' to capture it partly, and '+rows.filter(row=>row.visual_outcome==='Main action missing').length+' to omit the main action.';
    }
    node('repairHeading').textContent = title;
    node('repairJson').href = path;
    repairDetails(record, requestedAttempt);
    node('repairStatus').textContent = '';
    node('repairContent').hidden = false;
  } catch (error) {
    if (request === repairRequest) node('repairStatus').textContent = error.message;
  }
}
