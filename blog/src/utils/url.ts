const base = import.meta.env.BASE_URL;

// BASE_URL을 고려해 사이트 내부 링크를 만든다.
export function withBase(path: string): string {
  const b = base.replace(/\/$/, '');
  const p = '/' + path.replace(/^\//, '');
  const joined = (b + p).replace(/\/+$/, '');
  return joined === '' ? '/' : joined;
}

// 키워드를 URL-safe slug로 (페이지 경로용)
export function keywordSlug(kw: string): string {
  return encodeURIComponent(kw.trim().toLowerCase().replace(/\s+/g, '-'));
}
