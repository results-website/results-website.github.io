'use strict';

const panelCopyControls = new WeakMap();

function setPanelCode(panel, source, placeholder = '') {
  panelCopyControls.get(panel)?.remove();
  panel.textContent = source || placeholder;
  if (!source) return;

  const controls = document.createElement('div');
  const button = document.createElement('button');
  button.type = 'button';
  button.textContent = 'Copy code';
  if (panel.id) button.setAttribute('aria-controls', panel.id);
  const status = document.createElement('span');
  status.setAttribute('role', 'status');
  controls.append(button, ' ', status);
  panel.before(controls);
  panelCopyControls.set(panel, controls);

  button.onclick = async () => {
    try {
      await navigator.clipboard.writeText(source);
    } catch {
      if (!button.isConnected) return;
      const range = document.createRange();
      range.selectNodeContents(panel);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      let copied = false;
      try {
        copied = document.execCommand('copy');
      } catch {
        // Keep the source selected for the browser's Copy command.
      }
      if (!copied) {
        status.textContent = 'Code selected. Use your device’s Copy command.';
        return;
      }
      selection.removeAllRanges();
    }
    status.textContent = 'Copied!';
  };
}
