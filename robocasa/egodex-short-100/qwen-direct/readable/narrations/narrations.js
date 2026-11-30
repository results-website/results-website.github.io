const byId = id => document.getElementById(id);
const video = byId('video');
const select = byId('clip');
const featured = [
  ['Brown egg', 'part2/basic_pick_place/16601'],
  ['Phone wipe', 'part5/wipe_screen/1365'],
  ['Extra plate transfer', 'part5/stack_unstack_plates/4785'],
  ['Remote batteries', 'part3/open_close_insert_remove_tupperware/3432'],
  ['Bottle and cup', 'part4/pour/1358']
];
let sample;
let current;
let cueButtons = [];
let pendingSeek = null;

function clipUrl(id) {
  return '?clip=' + encodeURIComponent(id);
}

function highlight(time) {
  current.segments.forEach((segment, index) => {
    const active = time >= segment.start_s && time < segment.end_s;
    cueButtons[index].setAttribute('aria-current', active ? 'true' : 'false');
  });
}

function seek(time) {
  if (!video.readyState) {
    pendingSeek = time;
    return;
  }
  pendingSeek = null;
  video.currentTime = Math.min(time, video.duration);
  highlight(video.currentTime);
}

function cueButton(segment) {
  const button = document.createElement('button');
  button.type = 'button';
  const time = document.createElement('span');
  time.className = 'time';
  time.textContent = segment.start_s.toFixed(1) + '–' + segment.end_s.toFixed(1) + ' s';
  const text = document.createElement('span');
  for (const part of segment.text.split(' | ')) {
    const line = document.createElement('span');
    line.className = 'cue-part';
    line.textContent = part;
    text.append(line);
  }
  button.append(time, text);
  button.addEventListener('click', () => seek(segment.start_s));
  return button;
}

function show(id) {
  let row = sample.clips.find(clip => clip.id === id);
  byId('error').textContent = '';
  if (!row) {
    if (id) byId('error').textContent = 'This clip is outside the narration sample. Showing the egg recording.';
    row = sample.clips.find(clip => clip.id === featured[0][1]);
  }
  current = row;
  const query = new URLSearchParams(location.search);
  const attempt = query.get("clip") === row.id ? query.get("attempt") : null;
  displayPlannerComparison(row.id, row.title);
  displayCaptionLanguage(row.id, row.title);
  displayNarrationRepair(row.id, row.title, attempt);
  pendingSeek = null;
  select.value = row.id;
  const index = sample.clips.indexOf(row);
  byId('previous').disabled = index === 0;
  byId('next').disabled = index === sample.clips.length - 1;
  byId('identity').textContent = row.id + ' · ' + (row.frames / row.fps).toFixed(2) + ' s';
  byId('title').textContent = row.title;
  byId('task').textContent = row.taskLabel;
  byId('grade').dataset.grade = row.review.sequence;
  byId('grade').textContent = sample.grades[row.review.sequence];
  byId('note').textContent = row.review.note;
  byId('qwen').textContent = row.qwenCaption;
  byId('comparison').open = false;
  byId('source').open = false;
  byId('source-id').textContent = row.sourceClip;
  byId('shard').href = 'https://huggingface.co/datasets/' + sample.repository + '/blob/' + sample.revision + '/' + row.shard;
  byId('program').href = '../' + clipUrl(row.id) + '&pass=cycle';
  video.pause();
  video.src = row.video;
  cueButtons = row.segments.map(cueButton);
  byId('cues').replaceChildren(...cueButtons.map(button => {
    const item = document.createElement('li');
    item.append(button);
    return item;
  }));
  highlight(0);
  history.replaceState(null, '', clipUrl(row.id) + (attempt ? '&attempt=' + encodeURIComponent(attempt) : '') + location.hash);
}

async function init() {
  const response = await fetch('sample.json');
  if (!response.ok) throw Error('The narration records could not be loaded.');
  sample = await response.json();
  for (const clip of sample.clips) select.add(new Option(clip.title, clip.id));
  for (const [name, id] of featured) {
    const link = document.createElement('a');
    link.href = clipUrl(id);
    link.textContent = name;
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      show(id);
    });
    byId('featured').append(link);
  }
  select.addEventListener('change', () => show(select.value));
  byId('previous').addEventListener('click', () => show(sample.clips[select.selectedIndex - 1].id));
  byId('next').addEventListener('click', () => show(sample.clips[select.selectedIndex + 1].id));
  video.addEventListener('loadedmetadata', () => {
    if (pendingSeek !== null) seek(pendingSeek);
  });
  for (const event of ['timeupdate', 'seeked']) video.addEventListener(event, () => highlight(video.currentTime));
  show(new URLSearchParams(location.search).get('clip'));
}

init().catch(error => { byId('error').textContent = error.message; });
