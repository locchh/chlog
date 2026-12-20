
# [/src](../src) Directory Structure Explained

## **[assets/](../src/assets)**
- **Purpose**: Static assets that need processing (images, fonts, etc.)
- **Usage**: Place images here that need optimization/processing by Astro
- **Example**: Blog placeholder images, hero images

## **[components/](../src/components)**
- **Purpose**: Reusable UI components
- **Usage**: Astro components used across multiple pages
- **Files**: [Header.astro](../src/components/Header.astro), [Footer.astro](../src/components/Footer.astro), [BaseHead.astro](../src/components/BaseHead.astro), [FormattedDate.astro](../src/components/FormattedDate.astro), [HeaderLink.astro](../src/components/HeaderLink.astro)
- **Import**: `import Header from '../components/Header.astro'`

## **[consts.ts](../src/consts.ts)**
- **Purpose**: Global constants and configuration
- **Usage**: Site-wide data like title, description
- **Import**: `import { SITE_TITLE, SITE_DESCRIPTION } from '../consts'`

## **[content/](../src/content)**
- **Purpose**: Blog posts and content collections
- **Usage**: Markdown/MDX files with frontmatter schema validation
- **Structure**: [content/blog/](../src/content/blog) contains all blog posts
- **Access**: `getCollection('blog')` to retrieve posts

## **[content.config.ts](../src/content.config.ts)**
- **Purpose**: Content collection schema definitions
- **Usage**: Type-safe frontmatter validation for blog posts
- **Defines**: Required fields like `title`, `description`, `pubDate`, etc.

## **[layouts/](../src/layouts)**
- **Purpose**: Page layout templates
- **Usage**: Shared HTML structure for specific page types
- **Files**: [BlogPost.astro](../src/layouts/BlogPost.astro) - layout for individual blog posts

## **[pages/](../src/pages)**
- **Purpose**: File-based routing (Astro's core feature)
- **Usage**: Each `.astro` or `.md` file becomes a route
- **Structure**:
  - [index.astro](../src/pages/index.astro) → `/` (homepage)
  - [about.astro](../src/pages/about.astro) → `/about`
  - [blog/index.astro](../src/pages/blog/index.astro) → [/blog](../src/pages/blog)
  - `blog/[...slug].astro` → `/blog/[post-name]`

## **[styles/](../src/styles)**
- **Purpose**: Global CSS and styling
- **Usage**: Site-wide styles, CSS variables, fonts
- **Files**: [global.css](../src/styles/global.css) - Bear Blog-inspired styling

## **How They Work Together**
1. **Pages** use **Components** and **Layouts**
2. **Content** is structured via **content.config.ts**
3. **Constants** provide site-wide data
4. **Styles** are imported globally via components
5. **Assets** are processed and optimized by Astro

This structure follows Astro's conventions and enables automatic routing, content management, and component reusability.