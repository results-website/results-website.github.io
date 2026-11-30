'use strict';

let languageRequest = 0;
let languageIndex;

async function displayCaptionLanguage(id, title) {
  const request = ++languageRequest;
  const node = name => document.getElementById(name);
  node('languageContent').hidden = true;
  node('languageStatus').textContent = 'Loading caption-first program…';
  try {
    languageIndex ||= readRepairJson('language/index.json').catch(error => {
      languageIndex = null;
      throw error;
    });
    const path = 'language/clips/' + id + '.json';
    const [index, record] = await Promise.all([languageIndex, readRepairJson(path)]);
    if (request !== languageRequest) return;
    const rows = index.clips;
    const matches = field => rows.filter(x => x[field] === 'Matches').length;
    node('languageSummary').textContent = rows.filter(x => x.selected !== null).length + ' of ' + rows.length + ' recordings yielded a program that ran in both layouts. Reading the selected Python against the caption, Codex judged ' + matches('review') + ' to match the main flow across the full sample. The earlier visual repair run matched ' + matches('prior_review') + ' under the same caption rubric.';
    node('languageSummary').textContent += ' ' + rows.filter(x => x.passes_geometry).length + ' passed every checked geometric effect in both layouts. Later revisions were selected on ' + rows.filter(x => x.selected > 0).length + ' clips.';
    node('languageHeading').textContent = title;
    node('languageReview').textContent = record.review.outcome + ' · ' + record.review.note + ' Earlier program: ' + record.review.prior + '. ' + record.review.prior_note;
    const select = node('languageStage');
    select.replaceChildren(new Option('Final selection', 'final'), ...record.attempts.map(a =>
      new Option(a.attempt === 0 ? 'First draft' : 'Revision ' + a.attempt, String(a.attempt))));
    function showStage() {
      const i = select.value === 'final' ? record.selected : Number(select.value);
      const a = i === null ? null : record.attempts[i];
      const g = a?.grade;
      node('languageChecks').textContent = a ? (a.error || a.layouts.filter(l => l.ok).length + '/2 layouts passed all geometric effect checks. ' + [...new Set(a.layouts.flatMap(l => l.checks.filter(c => !c[1]).map(c => c[0])))].join(', ')) : 'No candidate qualified for selection. Inspect each attempt for the reason.';
      setPanelCode(node('languageSource'), a?.source, 'No compiled source for this selection.');
      node('languageReading').textContent = g ? g.account + '\n\nBindings and movements extracted directly from the Python\n' + g.source_facts : 'No independent code reading for this version.';
      const list = node('languageCues');
      list.replaceChildren();
      for (const [i, cue] of record.cues.entries()) {
        const li = document.createElement('li');
        const mark = g?.cues[i];
        li.textContent = cue.text + ' · ' + (mark ? mark.grade + ' — ' + mark.reason : 'Unscored');
        list.append(li);
      }
      for (const extra of g?.extras || []) {
        const li = document.createElement('li');
        li.textContent = 'Additional action flagged by Qwen — ' + extra;
        list.append(li);
      }
      node('languagePlan').textContent = a ? [a.plan, ...(a.stages ? [JSON.stringify(a.stages, null, 2)] : [])].join('\n\n') : '';
    }
    select.onchange = showStage;
    showStage();
    node('languageRecord').href = path;
    node('languageContent').hidden = false;
    node('languageStatus').textContent = '';
  } catch (error) {
    if (request === languageRequest) node('languageStatus').textContent = 'Caption-first results could not be loaded.';
  }
}
