/**
 * Additive filter feedback layer.
 *
 * Pages keep their own filtering, URL-sync and reset logic. This module only
 * observes controls inside a [data-filterbar] container and renders a small
 * "Active filters" chip strip into [data-filter-status]. Clicking a chip clears
 * that control and dispatches the same event the page already listens for, so
 * no filtering behaviour is duplicated or replaced.
 */
type FilterControl = HTMLInputElement | HTMLSelectElement;

function isSelect(c: FilterControl): c is HTMLSelectElement {
  return c instanceof HTMLSelectElement;
}

function setupBar(bar: HTMLElement) {
  const status = bar.querySelector<HTMLElement>('[data-filter-status]');
  const controls = Array.from(bar.querySelectorAll<FilterControl>('input, select'));
  if (!status || controls.length === 0) return;

  const labelOf = (c: FilterControl) =>
    c.getAttribute('data-filter-label') || c.getAttribute('aria-label') || c.name || 'Filter';

  const valueOf = (c: FilterControl) => {
    if (isSelect(c)) {
      if (!c.value) return '';
      const option = c.options[c.selectedIndex];
      return (option?.textContent || c.value).trim();
    }
    return c.value.trim();
  };

  // Rendering is idempotent: a click on a chip blurs a text input, which fires
  // a `change` event. Re-creating the chips at that moment would replace the
  // very button being clicked and cancel the click.
  let lastSignature: string | null = null;

  const clear = (c: FilterControl) => {
    c.value = '';
    c.dispatchEvent(new Event(isSelect(c) ? 'change' : 'input', { bubbles: true }));
  };

  const resetAll = () => {
    for (const c of controls) {
      c.value = '';
      c.dispatchEvent(new Event(isSelect(c) ? 'change' : 'input', { bubbles: true }));
    }
    render();
  };

  const render = () => {
    const signature = controls.map((c) => c.value).join('\u0000');
    if (signature === lastSignature) return;
    lastSignature = signature;
    status.replaceChildren();
    const active = controls.filter((c) => valueOf(c));
    if (active.length === 0) return;

    const lead = document.createElement('span');
    lead.className = 'filter-label';
    lead.textContent = 'Active filters:';
    status.appendChild(lead);

    for (const c of active) {
      const chip = document.createElement('span');
      chip.className = 'chip';
      const text = document.createElement('span');
      text.textContent = `${labelOf(c)}: ${valueOf(c)}`;
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = '×';
      button.setAttribute('aria-label', `Clear ${labelOf(c)} filter`);
      button.addEventListener('click', () => clear(c));
      chip.append(text, button);
      status.appendChild(chip);
    }

    const clearAll = document.createElement('button');
    clearAll.type = 'button';
    clearAll.className = 'button small';
    clearAll.textContent = 'Clear all';
    clearAll.addEventListener('click', resetAll);
    status.appendChild(clearAll);
  };

  bar.addEventListener('input', render);
  bar.addEventListener('change', render);
  bar.querySelector<HTMLElement>('[data-filter-reset]')?.addEventListener('click', () => {
    // A page-level reset handler may run first; re-render after it settles.
    queueMicrotask(render);
  });
  window.addEventListener('popstate', () => queueMicrotask(render));
  render();
}

for (const bar of Array.from(document.querySelectorAll<HTMLElement>('[data-filterbar]'))) {
  setupBar(bar);
}
