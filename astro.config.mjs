// @ts-check

import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import { defineConfig } from 'astro/config';

// https://astro.build/config
export default defineConfig({
	site: 'https://locchh.github.io/chlog',
	base: '/chlog',
	output: 'static',
	redirects: {
		'/blog/trending_tools_may_2026': '/chlog/blog/interesting_things_may_2026/',
		'/blog/new_things_sep_2026': '/chlog/blog/interesting_things_in_september_2026/',
		'/blog/to_pixel_perfection_and_beyond': '/chlog/blog/to_coding_and_beyond/',
		'/blog/from_coding_and_beyond': '/chlog/blog/to_coding_and_beyond/',
		'/blog/who_checks_the_checker': '/chlog/blog/how_to_evaluate_ai_agents/',
	},
	integrations: [mdx(), sitemap()],
	markdown: {
		syntaxHighlight: {
			type: 'shiki',
			excludeLangs: ['mermaid'],
		},
	},
	vite: {
		optimizeDeps: {
			include: ['mermaid'],
		},
	},
});
