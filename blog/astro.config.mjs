// @ts-check
import { defineConfig } from 'astro/config';

// GitHub Pages 배포 시 아래 두 값을 실제 저장소에 맞게 수정하세요.
//  - site: https://<github-username>.github.io
//  - base: '/<repo-name>'   (User/Org 페이지면 '/')
// 예) 사용자명 amplab, 저장소 econBlog → site, base 아래와 같이.
export default defineConfig({
  site: 'https://HyeokyYun.github.io',
  base: '/econBlog',
  trailingSlash: 'ignore',
});
