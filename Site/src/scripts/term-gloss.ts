/**
 * Iteration 53 contextual-gloss toggle behaviour.
 *
 * Gloss popovers are server-rendered `<span class="term-gloss-pop"
 * hidden>` notes next to their term buttons (see gloss-terms.mjs).
 * This module only toggles them: click/Enter/Space on the term button
 * (native button semantics), Escape closes and refocuses the button,
 * clicking elsewhere closes. Opening one closes any other. No hover
 * behaviour; nothing is hidden that the reader has not opened, and
 * the full record remains reachable by ordinary link.
 */

type GlossButton = HTMLButtonElement;

function popoverFor(btn: GlossButton): HTMLElement | null {
  const id = btn.getAttribute('aria-describedby');
  return id ? document.getElementById(id) : null;
}

function setOpen(btn: GlossButton, open: boolean) {
  const pop = popoverFor(btn);
  if (!pop) return;
  pop.hidden = !open;
  btn.setAttribute('aria-expanded', String(open));
}

function closeAll(except?: GlossButton) {
  for (const btn of Array.from(document.querySelectorAll<GlossButton>('.term-gloss-btn[aria-expanded="true"]'))) {
    if (btn !== except) setOpen(btn, false);
  }
}

for (const btn of Array.from(document.querySelectorAll<GlossButton>('.term-gloss-btn'))) {
  btn.addEventListener('click', () => {
    const open = btn.getAttribute('aria-expanded') === 'true';
    closeAll(btn);
    setOpen(btn, !open);
  });
}

document.addEventListener('keydown', (ev) => {
  if (ev.key !== 'Escape') return;
  const open = document.querySelector<GlossButton>('.term-gloss-btn[aria-expanded="true"]');
  if (!open) return;
  setOpen(open, false);
  open.focus();
});

document.addEventListener('click', (ev) => {
  const target = ev.target as HTMLElement | null;
  if (!target || target.closest('.term-gloss')) return;
  closeAll();
});
