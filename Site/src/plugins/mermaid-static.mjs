/**
 * Static rendering for mermaid flowchart blocks in field documents
 * (Iteration 96, I95-F02).
 *
 * The PI field documents contain ```mermaid flowchart blocks (a schematic
 * process workflow per document). No mermaid renderer exists in this
 * site's dependency tree — and none may be added without explicit
 * authorization — so the blocks rendered as syntax-highlighted code,
 * defeating the diagram. This rehype plugin converts each flowchart
 * block at build time into a static, accessible step visual:
 *
 * - nodes render as stacked boxes in first-appearance (reading) order,
 *   grouped into connected components;
 * - decision nodes ({...}) are visually distinct and prefixed "Decision";
 * - branch labels (yes/no, -->|label|) and non-sequential edges (loops,
 *   cross-links) are annotated under their source box;
 * - the original flowchart source is preserved verbatim in a collapsed
 *   <details> fallback, so no information is lost if the visual fails.
 *
 * Presentation only: labels and edges come from the block text itself;
 * nothing is inferred. If a block does not parse as a simple flowchart
 * (nodes + --> edges), it is left unchanged.
 */

function textOf(node) {
  if (node.type === 'text') return node.value || '';
  return (node.children || []).map(textOf).join('');
}

function el(tagName, properties, children) {
  return { type: 'element', tagName, properties: properties || {}, children: children || [] };
}

function txt(value) {
  return { type: 'text', value: String(value) };
}

// Sequential tokenizer per line: node, edge operator (+ optional label),
// node, ... — so edge-label words ("no", "mobility control") are never
// mistaken for node IDs.
const NODE_AT_RE = /^([A-Za-z][A-Za-z0-9_]*)\s*(?:\[([^\]]*)\]|\{([^}]*)\})?/;
const EDGE_AT_RE = /^\s*(?:-->(?:\s*\|([^|]*)\|)?|--\s*([^->]*?)\s*-->)\s*/;

function parseFlowchart(source) {
  const nodes = new Map(); // id -> {id,label,decision,order}
  const edges = []; // {from,to,label}
  const order = [];
  const ensure = (id, label, decision) => {
    if (!nodes.has(id)) {
      nodes.set(id, { id, label: label || id, decision: !!decision, order: order.length });
      order.push(id);
    } else if (label) {
      const n = nodes.get(id);
      n.label = label;
      if (decision) n.decision = true;
    }
    return nodes.get(id);
  };
  for (const rawLine of String(source).split(/\r?\n/)) {
    const line = rawLine.trim();
    if (!line || line.startsWith('%%') || /^flowchart\b/.test(line) || /^graph\b/.test(line)) continue;
    let rest = line;
    let prevId = null;
    let pendingLabel = '';
    while (rest) {
      const nm = rest.match(NODE_AT_RE);
      if (!nm) break;
      const label = nm[2] != null ? nm[2].trim() : nm[3] != null ? nm[3].trim() : '';
      ensure(nm[1], label, nm[3] != null);
      if (prevId) edges.push({ from: prevId, to: nm[1], label: pendingLabel });
      prevId = nm[1];
      rest = rest.slice(nm[0].length);
      const em = rest.match(EDGE_AT_RE);
      if (!em) break;
      pendingLabel = (em[1] != null ? em[1] : em[2] || '').trim();
      rest = rest.slice(em[0].length);
      if (!rest) break;
    }
  }
  return { nodes, edges, order };
}

function componentsOf(order, edges) {
  const parent = new Map(order.map((id) => [id, id]));
  const find = (x) => {
    let r = x;
    while (parent.get(r) !== r) r = parent.get(r);
    let y = x;
    while (parent.get(y) !== y) { const nxt = parent.get(y); parent.set(y, r); y = nxt; }
    return r;
  };
  for (const e of edges) {
    const ra = find(e.from);
    const rb = find(e.to);
    if (ra !== rb) parent.set(ra, rb);
  }
  const groups = new Map();
  for (const id of order) {
    const r = find(id);
    if (!groups.has(r)) groups.set(r, []);
    groups.get(r).push(id);
  }
  return [...groups.values()];
}

function renderFlowchart(source) {
  const { nodes, edges, order } = parseFlowchart(source);
  if (!order.length || !edges.length) return null;
  const outgoing = new Map(order.map((id) => [id, []]));
  for (const e of edges) outgoing.get(e.from)?.push(e);

  const componentEls = componentsOf(order, edges).map((comp) => {
    const pos = new Map(comp.map((id, i) => [id, i]));
    const items = comp.map((id, idx) => {
      const node = nodes.get(id);
      const boxChildren = node.decision
        ? [el('span', { className: ['flow-node-kind'] }, [txt('Decision — ')])]
        : [];
      boxChildren.push(txt(node.label));
      const kids = [el('div', { className: node.decision ? ['flow-node', 'flow-decision'] : ['flow-node'] }, boxChildren)];
      const notes = (outgoing.get(id) || []).filter((e) => {
        const sequential = pos.get(e.to) === idx + 1 && !e.label;
        return !sequential;
      });
      if (notes.length) {
        kids.push(el('ul', { className: ['flow-edges'] }, notes.map((e) => {
          const target = nodes.get(e.to);
          const loop = pos.has(e.to) && pos.get(e.to) < idx;
          const head = e.label ? `${e.label} → ` : '→ ';
          return el('li', {}, [txt(head + (target ? target.label : e.to) + (loop ? ' (loops back)' : ''))]);
        })));
      }
      if (idx < comp.length - 1) {
        kids.push(el('div', { className: ['flow-arrow'], ariaHidden: 'true' }, [txt('↓')]));
      }
      return el('li', {}, kids);
    });
    return el('div', { className: ['flow-component'] }, [el('ol', { className: ['flow-steps'] }, items)]);
  });

  return el('figure', { className: ['flow-figure'] }, [
    el('figcaption', {}, [txt('Schematic workflow — boxes in reading order; branch and loop annotations appear under each box. The flowchart source is preserved below.')]),
    ...componentEls,
    el('details', { className: ['flow-source'] }, [
      el('summary', {}, [txt('Flowchart source')]),
      el('pre', {}, [el('code', {}, [txt(String(source).trim())])]),
    ]),
  ]);
}

function walk(node) {
  if (!node || !Array.isArray(node.children)) return;
  for (let i = 0; i < node.children.length; i++) {
    const child = node.children[i];
    if (child.type === 'element' && child.tagName === 'pre') {
      const text = textOf(child);
      if (/^\s*(flowchart|graph)\s+(LR|RL|TD|TB|BT)\b/.test(text)) {
        const rendered = renderFlowchart(text);
        if (rendered) {
          node.children[i] = rendered;
          continue;
        }
      }
    }
    walk(child);
  }
}

export default function mermaidStatic() {
  return (tree) => walk(tree);
}
