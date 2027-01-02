import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';
import { NEWS_CATEGORIES } from './consts';

const blog = defineCollection({
	// Load Markdown and MDX files in the `src/content/blog/` directory.
	loader: glob({ base: './src/content/blog', pattern: '**/*.{md,mdx}' }),
	// Type-check frontmatter using a schema
	schema: ({ image }) =>
		z.object({
			title: z.string(),
			description: z.string(),
			// Transform string to Date object
			pubDate: z.coerce.date(),
			updatedDate: z.coerce.date().optional(),
			heroImage: image().optional(),
			// Drafts are committed but never built/listed (see pages + rss).
			draft: z.boolean().default(false),
			// A post heavy with wide tables and long cells: smaller type on a wider page (see `.dense` in global.css).
			dense: z.boolean().default(false),
			// Language of the post, for browsers and screen readers. Set `lang: vi` for a Vietnamese post.
			lang: z.string().default('en'),
		}),
});

const text = z.string().trim().min(1);
const news = defineCollection({
	loader: glob({ base: './src/content/new', pattern: '**/*.md' }),
	schema: z.object({
		title: text,
		pubDate: z.coerce.date(),
		draft: z.boolean().default(false),
		items: z.array(z.object({
			title: text,
			date: z.coerce.date(),
			category: z.enum(NEWS_CATEGORIES),
			topic: text,
			summary: text,
			next: text,
			sources: z.array(z.object({
				label: text,
				url: z.string().url().regex(/^https?:\/\//i),
			})).min(1),
		})).min(1),
	}),
});

export const collections = { blog, news };
