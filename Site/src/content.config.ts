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

export const collections = { fields };
