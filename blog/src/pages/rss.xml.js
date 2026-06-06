import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';

export async function GET(context) {
  const posts = (await getCollection('posts'))
    .filter((p) => import.meta.env.PROD ? !p.data.draft : true)
    .sort((a, b) => b.data.pubDate.getTime() - a.data.pubDate.getTime());

  const base = import.meta.env.BASE_URL.replace(/\/$/, '');

  return rss({
    title: '에드의 경제 ABC',
    description: '매주 국내외 경제와 증시 이슈를 칼럼으로 쉽게 정리합니다.',
    site: context.site,
    items: posts.map((post) => ({
      title: post.data.title,
      pubDate: post.data.pubDate,
      description: post.data.summary,
      link: `${base}/posts/${post.id}`,
      categories: post.data.keywords,
    })),
    customData: '<language>ko-kr</language>',
  });
}
