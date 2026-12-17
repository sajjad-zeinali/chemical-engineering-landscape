/**
 * Local, dependency-free rehype plugin for field documents.
 *
 * It gives rendered headings stable ids (shared slug algorithm with the field
 * page), demotes the leading document title from h1 to h2 so the page has a
 * single h1, and adds table header scopes. It changes only presentation —
 * never the scientific text of a field document.
 */
export function slugify(text) {
  return String(text)
    .replace(/\[(?:CLM|SRC|QST)-[A-Za-z0-9_-]+\]/g, '')
    .replace(/`([^`]+)`/g, '$1')
    .replace(/[*_~]/g, '')
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '') || 'section';
}

function textOf(node) {
  if (node.type === 'text') return node.value;
  if (Array.isArray(node.children)) return node.children.map(textOf).join('');
  return '';
}

export default function headingIds() {
  return (tree) => {
    const used = new Map();
    let demotedTitle = false;
    const visit = (node, inThead = false, inTbody = false) => {
      if (node.type === 'element') {
        if (/^h[1-4]$/.test(node.tagName || '')) {
          if (node.tagName === 'h1' && !demotedTitle) {
            node.tagName = 'h2';
            const classes = String(node.properties?.className || '').split(/\s+/).filter(Boolean);
            classes.push('doc-title');
            node.properties = node.properties || {};
            node.properties.className = classes;
            demotedTitle = true;
          }
          const base = slugify(textOf(node));
          const seen = used.get(base) || 0;
          used.set(base, seen + 1);
          node.properties = node.properties || {};
          node.properties.id = seen === 0 ? base : `${base}-${seen}`;
        }
        if (node.tagName === 'th' && !node.properties?.scope) {
          node.properties = node.properties || {};
          node.properties.scope = inThead ? 'col' : 'row';
        }
      }
      const nextThead = node.tagName === 'thead' ? true : inThead;
      const nextTbody = node.tagName === 'tbody' ? true : inTbody;
      if (Array.isArray(node.children)) for (const child of node.children) visit(child, nextThead, nextTbody);
    };
    visit(tree);
  };
}
