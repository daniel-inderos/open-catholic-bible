// @ts-check
import { defineConfig } from 'astro/config';

// Static site. For GitHub Pages under a sub-path set BASE_PATH=/open-catholic-bible
// (and SITE_URL); on Vercel or a custom domain leave both unset.
export default defineConfig({
  site: process.env.SITE_URL || undefined,
  base: process.env.BASE_PATH || '/',
  output: 'static',
  trailingSlash: 'ignore',
  build: { format: 'directory' },
  // Pages folded into About in the design simplification; keep old links working.
  redirects: { '/roadmap': '/about/#roadmap', '/contribute': '/about/#contribute' },
  server: { port: 4321, host: true },
  // /policy/ renders ../docs/translation-policy.md, which lives outside web/; let the dev server read it.
  vite: { server: { fs: { allow: ['..'] } } },
  devToolbar: { enabled: false },
});
