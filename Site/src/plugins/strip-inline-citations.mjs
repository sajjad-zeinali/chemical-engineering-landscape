/**
 * Editorial presentation plugin.
 *
 * Field documents are derived from the immutable CONTENT-RELEASE-1.2 and keep
 * their inline claim/source/question markers as part of the scientific record.
 * This rehype plugin removes those markers from the rendered narrative only:
 * the source Markdown is never changed. The same markers are collected by the
 * data generator into field_citations.json and displayed in a separate,
 * expandable "References in this document" panel on each field page.
 *
 * Text inside inline code (for example a field cross-reference such as
 * `FLD-RE-01`) is left intact, because it is a structured cross-reference,
 * not a citation marker.
 */
const MARKER = /\[(?:CLM|SRC|QST)-[A-Za-z0-9_-]+\]/g;

// After a marker is removed, sentences such as
// "start with Navier–Stokes in [SRC-…]/[SRC-…], then …" would otherwise
// render as "start with Navier–Stokes in /, then …". Iteration 15 repairs
// only these mechanical dangling remnants — a preposition or slash left
// pointing at nothing, empty parentheses, doubled commas. No wording is
// added and no scientific statement is altered.
function repairRemnants(value, trimStart, trimEnd) {
  let out = value
    .replace(/\b(in|from|via|using|through|by|at|to|with)\s*\/\s*/gi, '')
    .replace(/\b(in|from|via|using|through|see|of|by|at|to|with)\s+(?=[,.;:!?%)\]])/gi, '')
    .replace(/\(\s*\)/g, '')
    .replace(/,\s*,/g, ',')
    .replace(/[ \t]{2,}/g, ' ')
    .replace(/ +([,.;:!?%)\]])/g, '$1')
    // Iteration 50: a marker removed between "," and "." ("… , [CLM].")
    // otherwise renders as ",." — the comma was only separating markers.
    .replace(/[,;:]\s*\.(?!\d)/g, '.')
    .replace(/\s+\//g, ' /');
  // Iteration 50: the old blanket trim ate the space separating this
  // text node from an adjacent inline element (e.g. "</strong>the"),
  // because repair runs on ANY node containing a marker, including
  // the node after a <strong>. Trim only at actual block boundaries:
  // start of a parent's children / end when no sibling follows.
  if (trimStart) out = out.replace(/^ +/, '');
  if (trimEnd) out = out.replace(/ +$/, '');
  return out;
}

function walk(node, parent) {
  if (Array.isArray(node.children)) {
    node.children.forEach((child, i) => {
      if (child.type === 'text' && !(parent && parent.type === 'element' && parent.tagName === 'code')) {
        if (MARKER.test(child.value)) {
          MARKER.lastIndex = 0;
          child.value = repairRemnants(
            child.value.replace(MARKER, ''),
            i === 0,
            i === node.children.length - 1,
          );
        } else {
          MARKER.lastIndex = 0;
        }
      }
      walk(child, node);
    });
  }
}

export default function stripInlineCitations() {
  return (tree) => walk(tree, null);
}
