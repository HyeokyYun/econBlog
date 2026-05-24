import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

// 발행용 주간 경제 정리 글. 파일: src/content/posts/2023-w01.md 형식
const posts = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/posts' }),
  schema: z.object({
    title: z.string(),
    pubDate: z.coerce.date(),
    year: z.number(),
    week: z.number(),
    period: z.string(), // 예: "2023/01/02 ~ 2023/01/08"
    summary: z.string(),
    keywords: z.array(z.string()).default([]),
    draft: z.boolean().default(false),
  }),
});

export const collections = { posts };
