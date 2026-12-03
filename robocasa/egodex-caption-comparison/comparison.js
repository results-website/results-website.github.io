'use strict';

const search = document.querySelector('#search');
const filter = document.querySelector('#filter');
const cards = Array.from(document.querySelectorAll('.case'), element => ({
  element,
  filters: element.dataset.filters.split(' '),
  text: element.querySelector('.case-head').textContent.toLowerCase()
    + ' ' + Array.from(element.querySelectorAll('.caption-text'), caption => caption.textContent.toLowerCase()).join(' '),
}));

function update() {
  const terms = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  let visible = 0;
  for (const card of cards) {
    const matches = terms.every(term => card.text.includes(term))
      && (!filter.value || card.filters.includes(filter.value));
    card.element.hidden = !matches;
    visible += Number(matches);
  }
  document.querySelector('#visible-count').textContent = `${visible} of ${cards.length} comparisons`;
  document.querySelector('#empty').hidden = visible > 0;
}

search.addEventListener('input', update);
filter.addEventListener('change', update);

document.querySelector('#cases').addEventListener('click', async event => {
  const button = event.target.closest('[data-copy]');
  if (!button) return;
  const source = button.closest('.python').querySelector('pre code');
  const status = button.nextElementSibling;
  try {
    await navigator.clipboard.writeText(source.textContent);
    status.textContent = 'Copied.';
  } catch {
    const range = document.createRange();
    range.selectNodeContents(source);
    const selection = window.getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    status.textContent = 'Code selected. Use your system copy shortcut.';
  }
});
