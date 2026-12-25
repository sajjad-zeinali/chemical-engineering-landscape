import type { APIRoute } from 'astro';
import fields from '../data/fields.json';
import topics from '../data/topics.json';
import questions from '../data/questions.json';
import faculty from '../data/faculty.json';
import pubs from '../data/pubs.json';
import claims from '../data/claims.json';
import sources from '../data/sources.json';
import trends from '../data/trends.json';
import vocab from '../data/vocab.json';
import eduPkg from '../data/educational-layer-1.2.json';
import subfieldMigration from '../data/subfield_migration.json';

// Iteration 14: dependency-free sitemap generated at build time from the
// same release-derived data as the pages themselves, so it cannot drift
// from the built routes. URLs use the configured `site` + Pages base path
// (https://sajjad-zeinali.github.io/chemical-engineering-landscape/).
export const GET: APIRoute = ({ site }) => {
  const base = import.meta.env.BASE_URL.replace(/\/?$/, '/');
  const urls: string[] = [
    '',
    'explore/',
    'taxonomy/',
    'faculty/',
    'questions/',
    'trends/',
    'institutions/',
    'evidence/',
    'datasets/',
    'search/',
    'about/',
    'methodology/',
    'guides/',
    // Iteration 56: shortlist & comparison workflow (personal state lives
    // in the browser; the page itself is a normal public route).
    'compare/',
    'domains/',
    'methods/',
    'technologies/',
    'subfields/',
    'topics/',
    'applications/',
  ];
  for (const g of ((eduPkg as any).guides || [])) urls.push('guides/' + g.slug + '/');
  const push = (prefix: string, rows: any[]) => rows.forEach((r) => urls.push(`${prefix}${r.id}/`));
  push('fields/', fields as any[]);
  // Iteration 153 (F-09 Stage 3A): migrated subfields are no longer
  // independent destinations (their URLs redirect to parent Section C).
  const migratedSubs = new Set((((subfieldMigration as any).migrated || (subfieldMigration as any).consolidated || []) as string[]));
  for (const f of fields as any[]) {
    for (const s of f.indicative_subfields || []) {
      if (s?.id && !migratedSubs.has(s.id)) urls.push(`subfields/${s.id}/`);
    }
  }
  push('topics/', topics as any[]);
  push('questions/', questions as any[]);
  push('faculty/', faculty as any[]);
  push('publications/', pubs as any[]);
  push('claims/', claims as any[]);
  push('sources/', sources as any[]);
  push('methods/', (vocab as any).methods || []);
  push('technologies/', (vocab as any).technologies || []);
  push('trends/', trends as any[]);

  const body = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ...urls.map((u) => `  <url><loc>${new URL(base + u, site).href}</loc></url>`),
    '</urlset>',
    '',
  ].join('\n');
  return new Response(body, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8' },
  });
};
