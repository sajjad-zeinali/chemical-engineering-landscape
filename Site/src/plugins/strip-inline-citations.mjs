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

function walk(node, parent) {
  if (node.type === 'text' && !(parent && parent.type === 'element' && parent.tagName === 'code')) {
    if (MARKER.test(node.value)) {
      MARKER.lastIndex = 0;
      node.value = node.value
        .replace(MARKER, '')
        .replace(/[ \t]{2,}/g, ' ')
        .replace(/ +([,.;:])/g, '$1')
        .replace(/^ +| +$/g, '');
    } else {
      MARKER.lastIndex = 0;
    }
  }
  if (Array.isArray(node.children)) {
    for (const child of node.children) walk(child, node);
  }
}

export default function stripInlineCitations() {
  return (tree) => walk(tree, null);
}
