# 에드의 경제 ABC (2023~2026)

2023년부터 2026년 현재까지 국내외 경제·주가·증권에 영향을 준 이슈를 **주 1회 칼럼**으로 풀어내는 블로그 프로젝트.

## 구조

```
econBlog/
├─ research/      # 발행 전 작업 공간 (핵심 주제·키워드·메모·출처)
│  ├─ 2023/ 2024/ 2025/ 2026/
│  │  ├─ _index-YYYY.md   # 그 해 주차별 핵심 키워드 마스터 인덱스
│  │  └─ YYYY-Wnn.md      # 주차별 정리 메모
│  └─ TEMPLATE.md         # 주차 정리 템플릿
├─ blog/          # Astro 정적 블로그 (발행용)
│  └─ src/content/posts/  # 발행 글 (.md)
└─ .github/workflows/deploy.yml  # GitHub Pages 자동 배포
```

## 작업 파이프라인

1. **핵심 주제·키워드 선정** → `research/<연도>/<연도>-Wnn.md`
2. **관련 내용 작성** (WebSearch로 실제 뉴스·지표 확인)
3. **블로그 글 작성** → `blog/src/content/posts/<연도>-wnn.md`
4. **블로그 개설** (Astro)
5. **배포** (GitHub Pages)

## 로컬 실행

```bash
cd blog
npm install
npm run dev      # 미리보기 http://localhost:4321
npm run build    # 정적 빌드 (dist/)
```

## 배포 (GitHub Pages)

1. GitHub에 저장소 생성 후 push
2. `blog/astro.config.mjs` 의 `site` / `base` 를 실제 저장소에 맞게 수정
3. 저장소 Settings → Pages → Source 를 **GitHub Actions** 로 설정
4. `main` 브랜치 push 시 `.github/workflows/deploy.yml` 가 자동 빌드·배포
