import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const fields = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/fields' }),
  schema: z.object({
    id: z.string(),
    title: z.string(),
    domain: z.string(),
    taxonomy_version: z.string(),
    status: z.enum(['COMPLETE', 'PARTIAL']),
  }).passthrough(),
});

const guides = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/guides' }),
  schema: z.object({
    id: z.string(),
    title: z.string(),
    type: z.enum(['worked_example', 'comparison', 'pathway']),
    related_ids: z.string().optional(),
  }).passthrough(),
});

export const collections = { fields, guides };
