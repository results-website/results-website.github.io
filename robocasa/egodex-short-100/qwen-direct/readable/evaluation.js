'use strict';

const evaluationQuestions = [
  ['caption', 'Does the caption describe the video?'],
  ['code_fidelity', 'Does the code perform the demonstrated actions?'],
  ['reconstruction', 'Can a reader recover the action from code alone?'],
  ['readability', 'Can a first-year CS student follow the code?'],
];
const gradeLabels = {full: 'Full', partial: 'Partial', miss: 'Miss', uncertain: 'Uncertain'};
const readabilityLabels = {full: 'Easy', partial: 'Effortful', miss: 'Opaque', uncertain: 'Uncertain'};

function fillJudgments(list, judgments) {
  list.replaceChildren();
  for (const [key, question] of evaluationQuestions) {
    const mark = judgments[key];
    if (!mark) continue;
    const term = document.createElement('dt');
    const labels = key === 'readability' ? readabilityLabels : gradeLabels;
    term.textContent = question + ' · ' + labels[mark.grade];
    const explanation = document.createElement('dd');
    explanation.textContent = mark.reason;
    list.append(term, explanation);
  }
}

function showEvaluation(record, latest) {
  const trial = programs.cycle.captionPilot;
  el('captionTrial').hidden = !trial;
  el('trialNotes').open = false;
  if (trial) {
    el('trialCaption').textContent = trial.caption;
    const verdict = {improved:'Improved',tied:'Comparable',regressed:'Worse'};
    el('trialReview').textContent = trial.review ? 'Codex visual review · ' + verdict[trial.review.judgment] + '. ' + trial.review.reason : '';
    el('nounHints').textContent = 'Possible names from the task label · ' + (trial.candidate_names.join(', ') || 'none');
    el('intervalNotes').replaceChildren();
    for (const interval of trial.intervals) {
      const li = document.createElement('li');
      li.textContent = 'Frames ' + interval.frames.join('–') + ' · ' + interval.note;
      el('intervalNotes').append(li);
    }
  }
  const measured = programs.cycle.measuredCaption;
  el('measuredCaptionPanel').hidden = !measured;
  if (measured) {
    el('measuredCaption').textContent = measured.caption;
    el('measuredMoves').replaceChildren();
    for (const [i, move] of measured.moves.entries()) {
      const li = document.createElement('li');
      const xy = measured.measurements.trace[i].final_right_forward_cm;
      li.textContent = move.item + ' · ' + move.side.toLowerCase() + ' of ' + measured.measurements.stationary +
        ' · right and forward offsets of ' + xy.join(', ') + ' cm';
      el('measuredMoves').append(li);
    }
  }
  const marks = record.evaluation || (latest && {caption: latest.caption});
  el('evaluation').hidden = !marks;
  if (!marks) return;
  el('evaluationData').href = 'clips/' + current.id + '/evaluation.json';
  fillJudgments(el('evalRows'), marks);
  el('evalStatus').textContent = !record.source
    ? 'Qwen3.5-9B scored the caption. No Python was emitted for this recording and pass.'
    : record.evaluation
      ? 'Qwen3.5-9B evaluated the exact Python shown above.'
      : 'The caption was evaluated. Program scores are available for passes 4 and 5.';
  el('blindPanel').hidden = !marks.blind_account;
  el('blindPanel').open = false;
  el('blindAccount').textContent = marks.blind_account || '';
  el('spotPanel').hidden = !record.spotCheck;
  fillJudgments(el('spotRows'), record.spotCheck || {});
}

function showEvaluationSummary(rows) {
  for (const [key, id] of [['firstStopReason', 'stopReasons'], ['editStopReason', 'editReasons']]) {
    const counts = new Map();
    for (const row of rows) {
      const reason = row[key];
      if (reason) counts.set(reason, (counts.get(reason) || 0) + 1);
    }
    for (const [reason, count] of [...counts.entries()].sort((a,b) => b[1] - a[1])) {
      const item = document.createElement('li');
      item.textContent = count + ' · ' + reason;
      el(id).append(item);
    }
  }
  const measured = rows.filter(row => row.hasMeasuredCaption);
  if (measured.length) {
    const links = el('measuredLinks');
    links.textContent = 'Object tracks, depth and fingertips supported an ordered list of transfers in ' +
      measured.length + ' of ' + rows.length + ' recordings. Compare the caption generated from those measurements: ';
    for (const row of measured) {
      const a = document.createElement('a');
      a.textContent = row.id.split('/').slice(-2).join(' / ').replaceAll('_',' ');
      a.href = link(row.id,'cycle') + '#measuredCaptionPanel';
      links.append(a);
    }
  }
  const paired = rows.filter(row => row.captionPilot);
  const summaries = [];
  for (const [group, name] of [['diagnostic','Previously inspected'],['additional','Additional random draw']]) {
    const clips = paired.filter(row => row.captionPilot.group === group);
    const count = judgment => clips.filter(row => row.captionPilot.judgment === judgment).length;
    summaries.push(name + ' (' + clips.length + ' clips) · ' + count('improved') + ' improved, ' + count('tied') + ' comparable, ' + count('regressed') + ' worse');
    for (const row of clips) {
      const a = document.createElement('a');
      a.textContent = row.id.split('/').slice(-2).join(' / ').replaceAll('_',' ');
      a.href = link(row.id,'cycle') + '#captionTrial';
      el('pilotLinks').append(a);
    }
  }
  el('pilotSummary').textContent = summaries.join('. ') + '. These are paired visual judgments by Codex.';
  const scored = rows.filter(row => row.grades);
  const clipsWithCode = rows.filter(row => row.hasCode).length;
  el('evalCoverage').textContent = scored.length + ' of ' + rows.length +
    ' recordings have caption scores. The compiler emitted programs for ' + clipsWithCode +
    '. Clips without Python contribute only to the caption score.';
  function renderTable() {
    const mode = el('aggregateMode').value;
    const table = el('evalTable').tBodies[0];
    table.replaceChildren();
    const agreement = [];
    for (const [key, question] of evaluationQuestions) {
      const counts = {full: 0, partial: 0, miss: 0, uncertain: 0};
      let compared = 0, matched = 0;
      for (const row of scored) {
        const grade = key === 'caption' ? row.grades.caption : row.grades[mode]?.[key];
        if (grade) counts[grade]++;
        const spot = key === 'caption' ? row.spotGrades?.caption : row.spotGrades?.[mode]?.[key];
        if (grade && spot) {
          compared++;
          if (grade === spot) matched++;
        }
      }
      const tr = table.insertRow();
      const th = document.createElement('th');
      th.scope = 'row';
      th.textContent = question;
      tr.append(th);
      for (const value of Object.values(counts)) tr.insertCell().textContent = value;
      tr.insertCell().textContent = Object.values(counts).reduce((sum, n) => sum + n, 0);
      agreement.push(matched + '/' + compared);
    }
    el('spotAgreement').textContent = 'Exact agreement with Qwen on the reviewed outputs, in table order: ' +
      agreement.join(' · ') + '. The spot-check includes every revised program, so it cannot estimate agreement across the dataset.';
  }
  el('aggregateMode').onchange = renderTable;
  renderTable();
  for (const row of scored.filter(row => row.spotChecked)) {
    const a = document.createElement('a');
    a.textContent = row.id.split('/').slice(-2).join(' / ').replaceAll('_', ' ');
    a.href = link(row.id, 'cycle') + '#evaluation';
    el('spotExamples').append(a);
  }
}
