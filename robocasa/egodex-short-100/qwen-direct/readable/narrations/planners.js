'use strict';

let plannerData;
let plannerRequest = 0;

async function displayPlannerComparison(id, title) {
  const node = name => document.getElementById(name);
  const request = ++plannerRequest;
  node('plannerContent').hidden = true;
  try {
    plannerData ||= readRepairJson('planners/results.json').catch(error => {
      plannerData = null;
      throw error;
    });
    const data = await plannerData;
    if (request !== plannerRequest) return;
    const modes = Object.keys(data.totals);
    const select = node('plannerChoice');
    if (!select.options.length) {
      select.replaceChildren(...modes.map(k => new Option(data.totals[k].label, k)));
      select.value = 'bounded';
      for (const [body, keys] of [
        ['plannerCounts',['label','plan_matches','correct_width','executed','matches','effects']],
        ['plannerFieldCounts',['label','padded_executed','padded_matches']]
      ]) {
        for (const row of Object.values(data.totals)) {
          const tr = document.createElement('tr');
          for (const key of keys) {
            const el = document.createElement(key === 'label' ? 'th' : 'td');
            if (key === 'label') el.scope = 'row';
            el.textContent = row[key];
            tr.append(el);
          }
          node(body).append(tr);
        }
      }
    }
    node('plannerClip').textContent = title;
    function show() {
      const original = data.clips[id][select.value];
      const fields = node('plannerFields');
      node('plannerFieldsChoice').hidden = !original.fields;
      const r = original.fields && fields.checked ? original.fields : original;
      node('plannerPlanReview').textContent = 'Raw plan · ' + original.plan_note;
      node('plannerReview').textContent = 'Program · ' + r.outcome + ' · ' + r.note;
      node('plannerChecks').textContent = r.error || (r.effects ? 'All checked effects passed in both layouts.' : r.executed ? 'Ran in both layouts. Some geometric effects failed.' : 'Execution stopped in a test layout.');
      node('plannerPlan').textContent = r.plan || 'No final plan was returned.';
      setPanelCode(node('plannerSource'), r.source, 'No compiled program.');
    }
    const query = new URLSearchParams(location.search);
    const requestedMode = query.get('clip') === id && query.get('planner');
    if (modes.includes(requestedMode)) select.value = requestedMode;
    node('plannerFields').checked = query.get('clip') === id && query.get('fields') === '1';
    node('plannerFields').onchange = show;
    select.onchange = () => { node('plannerFields').checked = false; show(); };
    show();
    node('plannerContent').hidden = false;
    node('plannerStatus').textContent = '';
  } catch {
    if (request === plannerRequest) node('plannerStatus').textContent = 'Planner comparison unavailable.';
  }
}
