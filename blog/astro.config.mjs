// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// GitHub Pages 배포 시 site/base를 실제 저장소에 맞게 설정.
//  - site: https://<github-username>.github.io
//  - base: '/<repo-name>'   (User/Org 페이지면 '/')
export default defineConfig({
  site: 'https://HyeokyYun.github.io',
  base: '/econBlog',
  trailingSlash: 'ignore',
  integrations: [sitemap()],
});
